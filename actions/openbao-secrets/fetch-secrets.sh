#!/usr/bin/env bash
# Run by action.yml, once per deploy, on the runner: logs in to OpenBao with the job's GitHub OIDC token (JWT auth) and
# writes one <name>.env per file of the secrets map's <TARGET> into $OUT_DIR, for the caller's deploy to stage, or, with
# EXPORT_ENV=true, exports the values to the rest of the job through $GITHUB_ENV and leaves no file.
#
# Environment (set by action.yml):
#   MAP           Path to the secrets map: {"<target>": {"<file>.env": {"<VARIABLE>": "<path>#<key>"}}}, the path being
#                 relative to the KV v2 mount (countdown/prod/tfl#app_key reads key app_key of secret/countdown/prod/tfl)
#   TARGET        Which key of the map to fetch (dev or prod)
#   ROLE          The OpenBao JWT role to log in as, e.g. countdown-server-prod
#   OUT_DIR       A new directory for the files
#   EXPORT_ENV    "true" to export to $GITHUB_ENV instead of leaving files
#   OPENBAO_ADDR  The OpenBao server
#   MOUNT         Where the KV v2 engine is mounted, e.g. secret
#   AUDIENCE      The audience of the OIDC token, which the role's bound_audiences must hold
#   ACTIONS_ID_TOKEN_REQUEST_URL, ACTIONS_ID_TOKEN_REQUEST_TOKEN   Set by GitHub when the job has id-token: write
#
# Only curl and jq: it also runs on self-hosted runner containers with nothing else installed. Every value is checked
# before anything is written where the deploy can see it, so a missing secret fails the job before the deploy starts.
# Values are never printed; tokens go to curl through header files, not its command line.
set -euo pipefail

: "${MAP:?}" "${TARGET:?}" "${ROLE:?}" "${OUT_DIR:?}" "${OPENBAO_ADDR:?}" "${MOUNT:?}" "${AUDIENCE:?}"
map="$MAP"
target="$TARGET"
out="${OUT_DIR%/}"
server="${OPENBAO_ADDR%/}"
mount="${MOUNT#/}"
mount="${mount%/}"
export_env="${EXPORT_ENV:-false}"

die() {
  echo "::error::$*" >&2
  exit 1
}

lap_start=$SECONDS
lap() {
  echo "  $1: $((SECONDS - lap_start))s"
  lap_start=$SECONDS
}

umask 077
tmp="$(mktemp -d)"
token=
# Revokes the token whatever happened, so it is useless after the job even if something kept it.
cleanup() {
  if [ -n "$token" ]; then
    local status
    status="$(curl -sS --max-time 15 -o /dev/null -w '%{http_code}' -X POST -H @"$tmp/token-header" \
      "$server/v1/auth/token/revoke-self" 2> /dev/null)" || status="no answer"
    case "$status" in
      2??) ;;
      *) echo "::warning::Couldn't revoke the OpenBao token ($status); it expires on its own TTL." >&2 ;;
    esac
  fi
  rm -rf "$tmp"
}
trap cleanup EXIT

# curl with a status code instead of a failure, the body in a file: curl_status <body file> <curl args...>
curl_status() {
  local body="$1"
  shift
  curl -sS --connect-timeout 10 --max-time 30 --retry 2 -o "$body" -w '%{http_code}' "$@"
}

# OpenBao's own error messages from a response body. They describe the request, not secret data.
errors_of() { jq -r '(.errors? // []) | map(tostring | gsub("\\s+"; " ") | sub(" $"; "")) | join("; ")' "$1" 2> /dev/null || true; }

# The map, checked as a whole before any request: every file a <name>.env, every variable a shell name, every value a
# <path>#<key> whose path is relative to the mount.
[ -f "$map" ] || die "There is no secrets map at $map."
problems="$(jq -r --arg t "$target" '
  def ref_ok: type == "string"
    and test("^[A-Za-z0-9_.-]+(/[A-Za-z0-9_.-]+)*#[^#\\s\\\\]+$")
    and (split("#")[0] | split("/") | all(. != "." and . != ".."));
  .[$t] as $m
  | if ($m | type) != "object" or ($m | length) == 0 then "the map has no target \($t)"
    else $m | to_entries[] | .key as $f
      | if ($f | test("^[A-Za-z0-9_.-]+\\.env$") | not) then "\($f | tojson) is not a file name like <name>.env"
        elif (.value | type) != "object" or (.value | length) == 0 then "\($f) has no variables"
        else .value | to_entries[]
          | if (.key | test("^[A-Za-z_][A-Za-z0-9_]*$") | not) then "\($f): \(.key | tojson) is not a variable name"
            elif (.value | ref_ok | not) then "\($f): \(.key): \(.value | tojson) is not <path>#<key>"
            else empty end
        end
    end' "$map" 2>&1)" || die "Can't read the secrets map $map: $problems"
[ -z "$problems" ] || die "The secrets map $map is wrong for $target: $(echo "$problems" | paste -sd ';' - | sed 's/;/; /g')"

# The job's OIDC token, for the OpenBao server as audience.
if [ -z "${ACTIONS_ID_TOKEN_REQUEST_URL:-}" ] || [ -z "${ACTIONS_ID_TOKEN_REQUEST_TOKEN:-}" ]; then
  die "No GitHub OIDC token to log in to OpenBao with: give the calling job \`permissions: id-token: write\`" \
    "(the job's permissions then need listing in full, e.g. contents: read). Pull requests from forks get none."
fi
printf 'Authorization: bearer %s\n' "$ACTIONS_ID_TOKEN_REQUEST_TOKEN" > "$tmp/oidc-header"
audience="$(jq -rn --arg a "$AUDIENCE" '$a | @uri')"
case "$ACTIONS_ID_TOKEN_REQUEST_URL" in *\?*) sep='&' ;; *) sep='?' ;; esac
status="$(curl_status "$tmp/oidc.json" -H @"$tmp/oidc-header" "$ACTIONS_ID_TOKEN_REQUEST_URL${sep}audience=$audience")" ||
  die "Couldn't reach GitHub for the job's OIDC token."
[ "$status" = 200 ] || die "GitHub refused the job's OIDC token: HTTP $status."
jwt="$(jq -r '.value // empty' "$tmp/oidc.json" 2> /dev/null || true)"
[ -n "$jwt" ] || die "GitHub's answer had no OIDC token."
echo "::add-mask::$jwt"

# Logs in as the role; the role's bound claims decide whether this repository, branch or environment may.
jq -n --arg role "$ROLE" --arg jwt "$jwt" '{role: $role, jwt: $jwt}' > "$tmp/login.json"
status="$(curl_status "$tmp/login-response.json" -X POST -H 'Content-Type: application/json' \
  --data-binary @"$tmp/login.json" "$server/v1/auth/jwt/login")" || die "Couldn't reach OpenBao at $server."
[ "$status" = 200 ] || die "OpenBao refused the login as role $ROLE: HTTP $status: $(errors_of "$tmp/login-response.json")"
token="$(jq -r '.auth.client_token // empty' "$tmp/login-response.json")"
rm -f "$tmp/login.json" "$tmp/login-response.json"
[ -n "$token" ] || die "OpenBao's login answer had no token."
echo "::add-mask::$token"
printf 'X-Vault-Token: %s\n' "$token" > "$tmp/token-header"
lap "login as $ROLE"

# Reads every entry into $stage, each distinct path once. The response bodies stay in $tmp, removed at the end.
stage="$tmp/stage"
mkdir "$tmp/kv" "$stage"
count=0
paths=0
while IFS=$'\t' read -r file variable path key; do
  # Paths are [A-Za-z0-9_.-] segments joined by /, so % can't clash.
  body="$tmp/kv/${path//\//%}.json"
  if [ ! -f "$body" ]; then
    status="$(curl_status "$body.part" -H @"$tmp/token-header" "$server/v1/$mount/data/$path")" ||
      die "Couldn't reach OpenBao to read $mount/$path."
    case "$status" in
      200) mv "$body.part" "$body" ;;
      403) die "Can't read $mount/$path (for $variable): HTTP 403, the policy of role $ROLE doesn't cover $mount/data/$path." ;;
      404) die "Can't read $mount/$path (for $variable): HTTP 404, there is no such secret (or its latest version is deleted)." ;;
      *) die "Can't read $mount/$path (for $variable): HTTP $status: $(errors_of "$body.part")" ;;
    esac
    paths=$((paths + 1))
  fi
  # The value, or an error saying what is wrong with it (never the value itself).
  if ! value="$(jq -r --arg k "$key" '(.data.data // {}) as $d
      | if ($d | type) != "object" or ($d | has($k) | not) then error("has no key")
        elif ($d[$k] | type) != "string" then error("is not a string")
        elif $d[$k] == "" then error("is empty")
        elif ($d[$k] | test("[\r\n]")) then error("has a line break")
        else $d[$k] end' "$body" 2>&1)"; then
    # One line per value: a line break would split an env file's entries, or inject variables into $GITHUB_ENV.
    die "$mount/$path#$key (for $variable) ${value#"jq: error (at "*"): "}."
  fi
  # Keep the value out of the job's log, should something print it.
  echo "::add-mask::$value"
  printf '%s=%s\n' "$variable" "$value" >> "$stage/$file"
  count=$((count + 1))
done < <(jq -r --arg t "$target" '.[$t] | to_entries[] | .key as $f | .value | to_entries[]
  | [$f, .key, (.value | split("#")[0]), (.value | split("#")[1])] | @tsv' "$map")
lap "read $count values from $paths paths"

rm -rf "$out"
if [ "$export_env" = true ]; then
  : "${GITHUB_ENV:?}"
  # Each value goes in with a delimiter of its own, as GitHub's docs advise for $GITHUB_ENV, so no value can end its own
  # entry (and none has a line break).
  for file in "$stage"/*.env; do
    while IFS= read -r line; do
      delimiter="openbao_$(od -An -N16 -tx1 /dev/urandom | tr -d ' \n')"
      printf '%s<<%s\n%s\n%s\n' "${line%%=*}" "$delimiter" "${line#*=}" "$delimiter" >> "$GITHUB_ENV"
    done < "$file"
  done
  echo "Exported $count secrets for $target to the job's environment"
else
  mkdir -p "$(dirname "$out")"
  mv "$stage" "$out"
  echo "Fetched $count secrets for $target into $(find "$out" -name '*.env' | wc -l | tr -d ' ') files"
fi
