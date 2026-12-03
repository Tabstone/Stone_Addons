#!/bin/sh
set -eu

OPTIONS_FILE="/data/options.json"
ENV_FILE="/tmp/addon_env.sh"

python3 - "$OPTIONS_FILE" > "$ENV_FILE" <<'PY'
import json
import re
import shlex
import sys
from pathlib import Path

reserved = {
    "HOME",
    "PATH",
    "TZ",
    "MDNS",
    "WEB_BIND",
    "SIDERELAY_MDNS",
    "SIDERELAY_WEB_BIND",
    "SIDERELAY_WEB_PORT",
    "SIDERELAY_DATA_DIR",
    "SIDERELAY_SECRETS_DIR",
    "SIDERELAY_IPA_INBOX_DIR",
}


def stringify(value):
    if value is None:
        return ""
    if isinstance(value, bool):
        return "true" if value else "false"
    return str(value)


options_path = Path(sys.argv[1])
options = json.loads(options_path.read_text(encoding="utf-8")) if options_path.is_file() else {}
if not isinstance(options, dict):
    raise SystemExit("SideRelay options must be a JSON object.")

values = {
    "TZ": stringify(options.get("TZ") or "Asia/Shanghai"),
    "SIDERELAY_MDNS": "0" if options.get("MDNS") is False else "1",
    "SIDERELAY_WEB_BIND": stringify(options.get("WEB_BIND") or "0.0.0.0"),
    "SIDERELAY_WEB_PORT": "18785",
    "SIDERELAY_DATA_DIR": "/config/data",
    "SIDERELAY_SECRETS_DIR": "/config/secrets",
    "SIDERELAY_IPA_INBOX_DIR": "/config/data/IPA-Inbox",
    "HOME": "/config/data",
}

for item in options.get("env_vars") or []:
    if not isinstance(item, dict):
        continue
    name = item.get("name")
    if not isinstance(name, str) or not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", name):
        continue
    if name in reserved:
        continue
    values[name] = stringify(item.get("value"))

for name, value in values.items():
    print(f"export {name}={shlex.quote(value)}")
PY
