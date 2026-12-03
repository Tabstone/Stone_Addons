#!/bin/sh
set -eu

DATA_DIR="/config/data"
SECRETS_DIR="/config/secrets"

mkdir -p "$DATA_DIR" "$DATA_DIR/IPA-Inbox" "$SECRETS_DIR"

migrate_dir() {
  source_dir="$1"
  target_dir="$2"
  if [ -d "$source_dir" ] && [ ! -L "$source_dir" ] \
    && [ -n "$(ls -A "$source_dir" 2>/dev/null || true)" ]; then
    cp -a "$source_dir/." "$target_dir/"
  fi
  rm -rf "$source_dir"
}

migrate_dir /var/lib/siderelay "$DATA_DIR"
migrate_dir /var/lib/siderelay-secrets "$SECRETS_DIR"

chown -R 10001:10001 "$DATA_DIR" "$SECRETS_DIR"
chmod 700 "$DATA_DIR"
chmod 700 "$SECRETS_DIR"
