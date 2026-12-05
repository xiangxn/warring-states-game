#!/usr/bin/env bash
#
# Serve the Demo A web-mobile build for local browser verification.
#
# Usage:
#   ../../07_Development/tools/serve_web_mobile.sh [--port 8123] [--host 127.0.0.1]
#
# Run with --help for details. See DEV_SERVER_USAGE.md next to this script.

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "${SCRIPT_DIR}/../.." && pwd)"
BUILD_DIR="${DEMO_A_WEB_ROOT:-${PROJECT_ROOT}/07_Development/GameClient/build/web-mobile}"
HOST="${DEMO_A_HOST:-127.0.0.1}"
PORT="${DEMO_A_PORT:-8123}"

usage() {
    cat <<'EOF'
Usage: serve_web_mobile.sh [options]

Serve the Demo A web-mobile build with Python's static HTTP server.

Options:
  -p, --port <port>   Port to listen on (default: 8123)
  -H, --host <host>   Bind address (default: 127.0.0.1)
                      Use 0.0.0.0 to expose the build on the LAN.
  -h, --help          Show this help

Environment:
  DEMO_A_PORT         Default port
  DEMO_A_HOST         Default bind address
  DEMO_A_WEB_ROOT     Override the web-mobile build directory

URLs (default):
  http://127.0.0.1:8123/
  http://127.0.0.1:8123/?demoView=glb&demoGlbPath=Characters/TestDummy/TestDummy_Game_v01/TestDummy_Game_v01

The server serves files only. It does not rebuild the Cocos project and has no
hot reload. Stop it with Ctrl+C.
EOF
}

while [[ $# -gt 0 ]]; do
    case "$1" in
        -h|--help)
            usage
            exit 0
            ;;
        -p|--port)
            if [[ $# -lt 2 ]]; then
                echo "Missing value for $1" >&2
                exit 2
            fi
            PORT="$2"
            shift 2
            ;;
        -H|--host)
            if [[ $# -lt 2 ]]; then
                echo "Missing value for $1" >&2
                exit 2
            fi
            HOST="$2"
            shift 2
            ;;
        *)
            echo "Unknown option: $1" >&2
            usage >&2
            exit 2
            ;;
    esac
done

if ! [[ "$PORT" =~ ^[0-9]+$ ]] || (( PORT < 1 || PORT > 65535 )); then
    echo "Invalid port: $PORT (expected 1-65535)" >&2
    exit 2
fi

if [[ ! -f "${BUILD_DIR}/index.html" ]]; then
    echo "web-mobile build not found: ${BUILD_DIR}" >&2
    echo "" >&2
    echo "Build it first:" >&2
    echo "  cd ${PROJECT_ROOT}/07_Development/GameClient" >&2
    echo "  /Applications/Cocos/Creator/3.8.6/CocosCreator.app/Contents/MacOS/CocosCreator \\" >&2
    echo "    --project \"\$PWD\" --build \"platform=web-mobile;debug=true\"" >&2
    exit 1
fi

if ! command -v python3 >/dev/null 2>&1; then
    echo "python3 not found. Install Python 3 or use another static file server." >&2
    exit 1
fi

DISPLAY_HOST="$HOST"
if [[ "$HOST" == "0.0.0.0" || "$HOST" == "::" ]]; then
    DISPLAY_HOST="127.0.0.1"
fi

echo "Serving: ${BUILD_DIR}"
echo "Bind:    ${HOST}:${PORT}"
echo ""
echo "Placeholder view:"
echo "  http://${DISPLAY_HOST}:${PORT}/"
echo "GLB test character view:"
echo "  http://${DISPLAY_HOST}:${PORT}/?demoView=glb&demoGlbPath=Characters/TestDummy/TestDummy_Game_v01/TestDummy_Game_v01"
if [[ "$HOST" == "0.0.0.0" || "$HOST" == "::" ]]; then
    echo ""
    echo "LAN: use your Mac's LAN IP with port ${PORT} (for example http://192.168.x.x:${PORT}/)."
fi
echo ""
echo "Press Ctrl+C to stop."
echo ""

cd "${BUILD_DIR}"
exec python3 -m http.server "${PORT}" --bind "${HOST}"
