#!/bin/sh
set -eu

cd /workspace

LOCK_HASH="$(
    sha256sum \
        package.json \
        pnpm-workspace.yaml \
        pnpm-lock.yaml \
        apps/web/package.json |
    sha256sum |
    cut -d ' ' -f 1
)"

HASH_FILE="/workspace/node_modules/.voyentra-lock-hash"

if [ ! -f "$HASH_FILE" ] || [ "$(cat "$HASH_FILE")" != "$LOCK_HASH" ]; then
    echo "Dependency changes detected. Installing dependencies..."
    pnpm install --frozen-lockfile
    printf '%s\n' "$LOCK_HASH" > "$HASH_FILE"
else
    echo "Dependencies unchanged. Skipping installation."
fi

exec pnpm --filter web dev --hostname 0.0.0.0
