
#!/usr/bin/env bash
set -euo pipefail

if [ "$#" -ne 3 ]; then
    echo "Usage: ./run.sh register_a.csv register_b.csv matches.csv"
    exit 1
fi

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

if [ -n "${PYTHON:-}" ]; then
    PYTHON_BIN="$PYTHON"
elif command -v python3 >/dev/null 2>&1; then
    PYTHON3_PATH="$(command -v python3)"
    if [[ "$PYTHON3_PATH" == *"/WindowsApps/"* ]]; then
        PYTHON_BIN="python"
    else
        PYTHON_BIN="python3"
    fi
elif command -v python >/dev/null 2>&1; then
    PYTHON_BIN="python"
else
    echo "Error: Python 3 is not installed."
    exit 1
fi

if ! "$PYTHON_BIN" -c "import rapidfuzz" >/dev/null 2>&1; then
    echo "Error: RapidFuzz 3.14.7 is not installed for $PYTHON_BIN."
    echo "Install it offline from the bundled wheels:"
    echo "$PYTHON_BIN -m pip install --no-index --find-links \"$SCRIPT_DIR/wheels\" rapidfuzz==3.14.7"
    exit 1
fi

exec "$PYTHON_BIN" \
    "$SCRIPT_DIR/production.py" \
    "$1" "$2" "$3"
