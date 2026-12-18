#!/usr/bin/env bash
# Tests fetch-secrets.sh against mock_openbao.py (GitHub's OIDC endpoint and OpenBao on a local port). Needs bash, curl,
# jq and python3. Run it from anywhere: bash actions/openbao-secrets/tests/test-fetch-secrets.sh
set -euo pipefail

here="$(cd "$(dirname "$0")" && pwd)"
script="$here/../fetch-secrets.sh"
work="$(mktemp -d)"
server_pid=
trap '[ -z "$server_pid" ] || kill "$server_pid" 2>/dev/null; rm -rf "$work"' EXIT

python3 "$here/mock_openbao.py" "$work/port" "$work/requests.log" &
server_pid=$!
disown
for _ in $(seq 50); do
  [ -s "$work/port" ] && break
  sleep 0.1
done
[ -s "$work/port" ] || {
  echo "the mock server didn't start" >&2
  exit 1
}
port="$(cat "$work/port")"

cat > "$work/map.json" << 'EOF'
{
  "prod": {
    "app.env": {"DB_USER": "app/prod/db#user", "DB_PASSWORD": "app/prod/db#password", "API_KEY": "app/prod/api#key"},
    "mail.env": {"SMTP_PASSWORD": "shared/smtp#password"}
  },
  "missing-key": {"app.env": {"DB_USER": "app/prod/db#user", "DB_HOST": "app/prod/db#host"}},
  "forbidden": {"app.env": {"DB_USER": "app/prod/db#user", "OTHER": "other/prod/thing#key"}},
  "missing-path": {"app.env": {"NOPE": "app/prod/nope#key"}},
  "empty": {"app.env": {"EMPTY": "app/prod/api#empty"}},
  "multiline": {"app.env": {"MULTI": "app/prod/api#multi"}},
  "number": {"app.env": {"NUMBER": "app/prod/api#number"}},
  "bad-ref": {"app.env": {"DB_USER": "app/prod/db"}},
  "bad-path": {"app.env": {"DB_USER": "app/../db#user"}},
  "bad-variable": {"app.env": {"DB-USER": "app/prod/db#user"}},
  "bad-file": {"../app.env": {"DB_USER": "app/prod/db#user"}}
}
EOF

failures=0
fail() {
  echo "FAIL: $current: $*" >&2
  failures=$((failures + 1))
}
expect_in() { grep -qF -- "$1" "$2" || fail "expected \"$1\" in $(basename "$2")"; }
expect_not_in() { ! grep -qF -- "$1" "$2" || fail "didn't expect \"$1\" in $(basename "$2")"; }

# Runs the script for a target, with the variables given after it overriding the defaults. Leaves its exit code in
# $code, its output in $work/stdout and $work/stderr, and the requests it made in $work/requests.log.
run() {
  current="$1"
  shift
  rm -rf "$work/out" "$work/github_env"
  : > "$work/requests.log"
  : > "$work/github_env"
  code=0
  env -i PATH="$PATH" HOME="$work" \
    MAP="$work/map.json" TARGET="$current" ROLE=test-role OUT_DIR="$work/out" EXPORT_ENV=false \
    OPENBAO_ADDR="http://127.0.0.1:$port/" MOUNT=secret AUDIENCE=https://openbao.example.test \
    ACTIONS_ID_TOKEN_REQUEST_URL="http://127.0.0.1:$port/oidc?api-version=2.0" \
    ACTIONS_ID_TOKEN_REQUEST_TOKEN=request-token GITHUB_ENV="$work/github_env" \
    "$@" bash "$script" > "$work/stdout" 2> "$work/stderr" || code=$?
}

# No secret value may appear in the output, whatever happened, other than in its own ::add-mask:: line.
expect_no_values_printed() {
  local value
  for value in db-pass api-key-123 smtp-secret s.client-token header.payload.signature "line one"; do
    if grep -qF -- "$value" < <(grep -vF '::add-mask::' "$work/stdout") || grep -qF -- "$value" "$work/stderr"; then
      fail "printed $value"
    fi
  done
}
expect_failure() {
  [ "$code" -ne 0 ] || fail "succeeded"
  [ ! -e "$work/out" ] || fail "left $work/out"
  [ ! -s "$work/github_env" ] || fail "wrote to GITHUB_ENV"
  expect_no_values_printed
}
expect_revoked() { expect_in "POST /v1/auth/token/revoke-self" "$work/requests.log"; }

# A good map: files with the values, each path read once, every value masked, the token revoked.
run prod
[ "$code" -eq 0 ] || fail "exited $code: $(cat "$work/stderr")"
printf 'DB_USER=app\nDB_PASSWORD=db-pass word\nAPI_KEY=api-key-123\n' | diff - "$work/out/app.env" || fail "app.env differs"
printf 'SMTP_PASSWORD=smtp-secret\n' | diff - "$work/out/mail.env" || fail "mail.env differs"
[ "$(ls "$work/out")" = "$(printf 'app.env\nmail.env')" ] || fail "unexpected files: $(ls "$work/out")"
[ "$(stat -c %a "$work/out/app.env" 2> /dev/null || stat -f %Lp "$work/out/app.env")" = 600 ] || fail "app.env isn't 600"
[ "$(grep -c 'GET /v1/secret/data/app/prod/db' "$work/requests.log")" = 1 ] || fail "read app/prod/db more than once"
expect_in "POST /v1/auth/jwt/login" "$work/requests.log"
expect_revoked
for value in app "db-pass word" api-key-123 smtp-secret s.client-token header.payload.signature; do
  expect_in "::add-mask::$value" "$work/stdout"
done
expect_no_values_printed
[ ! -s "$work/github_env" ] || fail "wrote to GITHUB_ENV"

# export-env: the values go to GITHUB_ENV, each with its own delimiter, and no file is left.
run prod EXPORT_ENV=true
[ "$code" -eq 0 ] || fail "exited $code: $(cat "$work/stderr")"
[ ! -e "$work/out" ] || fail "left $work/out"
parsed="$(awk '
  /<</ { if (!name) { split($0, a, "<<"); name = a[1]; delimiter = a[2]; value = ""; next } }
  name && $0 == delimiter { print name "=" value; name = ""; next }
  name { value = $0 }' "$work/github_env")"
[ "$parsed" = "$(printf 'DB_USER=app\nDB_PASSWORD=db-pass word\nAPI_KEY=api-key-123\nSMTP_PASSWORD=smtp-secret')" ] ||
  fail "GITHUB_ENV holds: $parsed"
[ "$(grep -c '<<openbao_[0-9a-f]\{32\}$' "$work/github_env")" = 4 ] || fail "delimiters aren't random"
expect_revoked
expect_no_values_printed

# A key the secret doesn't have: fails, naming it, with nothing deployed.
run missing-key
expect_failure
expect_in "secret/app/prod/db#host (for DB_HOST) has no key" "$work/stderr"
expect_revoked

# A path the role's policy doesn't cover: fails with the path and the 403.
run forbidden
expect_failure
expect_in "Can't read secret/other/prod/thing (for OTHER): HTTP 403" "$work/stderr"
expect_in "doesn't cover secret/data/other/prod/thing" "$work/stderr"
expect_revoked

run missing-path
expect_failure
expect_in "Can't read secret/app/prod/nope (for NOPE): HTTP 404" "$work/stderr"
expect_revoked

run empty
expect_failure
expect_in "(for EMPTY) is empty" "$work/stderr"

run multiline
expect_failure
expect_in "(for MULTI) has a line break" "$work/stderr"

run number
expect_failure
expect_in "(for NUMBER) is not a string" "$work/stderr"

# Maps that are wrong fail before any request.
for current in bad-ref bad-path bad-variable bad-file no-such-target; do
  run "$current"
  expect_failure
  expect_in "is wrong for $current" "$work/stderr"
  [ ! -s "$work/requests.log" ] || fail "made requests"
done

# No id-token: write: a clear message, and no request.
run prod ACTIONS_ID_TOKEN_REQUEST_URL= ACTIONS_ID_TOKEN_REQUEST_TOKEN=
expect_failure
expect_in "permissions: id-token: write" "$work/stderr"
[ ! -s "$work/requests.log" ] || fail "made requests"

# A role that doesn't exist: OpenBao's reason, and nothing to revoke.
run prod ROLE=nope
expect_failure
expect_in "OpenBao refused the login as role nope: HTTP 400: role \"nope\" could not be found" "$work/stderr"
expect_not_in "revoke-self" "$work/requests.log"

if [ "$failures" -gt 0 ]; then
  echo "$failures failed" >&2
  exit 1
fi
echo "All fetch-secrets.sh tests passed"
