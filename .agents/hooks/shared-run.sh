#!/bin/sh
# Runs a .agents/hooks adapter with whichever Python 3.11+ is available.
# Usage: sh .agents/hooks/shared-run.sh <adapter> [args...]
# Example: shared-run.sh claude-guard bash
# Git checks fail closed. Tool hooks report an explicit failure to their host.
dir=$(cd "$(dirname "$0")" && pwd)
adapter=$1
shift
if [ ! -f "$dir/$adapter.py" ]; then
  echo "shared-run.sh: required adapter $dir/$adapter.py not found" >&2
  exit 2
fi
for py in python3 python; do
  if "$py" -c "import sys; sys.exit(sys.version_info < (3, 11))" >/dev/null 2>&1; then
    exec "$py" -B "$dir/$adapter.py" "$@"
  fi
done
if py -3 -c "import sys; sys.exit(sys.version_info < (3, 11))" >/dev/null 2>&1; then
  exec py -3 -B "$dir/$adapter.py" "$@"
fi
echo "shared-run.sh: Python 3.11+ is required; $adapter was NOT checked. Install Python and retry; do not skip hooks." >&2
exit 2
