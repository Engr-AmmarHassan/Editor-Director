#!/usr/bin/env bash
# Editor Director Skill — Idempotent Environment Checker & Auto-Installer
# Usage:
#   bash scripts/setup.sh --check-only   # report what is installed without modifying system
#   bash scripts/setup.sh                # install missing agent skills & optional Python tools

set -euo pipefail

CHECK_ONLY=0
if [[ "${1:-}" == "--check-only" ]]; then
  CHECK_ONLY=1
fi

GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

ok()   { echo -e "${GREEN}[OK]${NC} $*"; }
warn() { echo -e "${YELLOW}[MISSING]${NC} $*"; }
have() { command -v "$1" >/dev/null 2>&1; }

echo "=== Editor Director Skill — Tool Check ==="
for cmd in ffmpeg ffprobe python3 node npx git blender uvx; do
  if have "$cmd"; then
    ok "$cmd found ($(command -v "$cmd"))"
  else
    warn "$cmd not found"
  fi
done

if [[ "$CHECK_ONLY" -eq 1 ]]; then
  echo ""
  echo "Check-only mode finished. Run 'bash scripts/setup.sh' (with internet) to install missing tools."
  exit 0
fi

echo ""
echo "=== Installing Core Agent Skills (requires Node.js + npx + internet) ==="
if have npx; then
  echo "-> Installing HyperFrames skills..."
  npx --yes skills add heygen-com/hyperframes || warn "HyperFrames skill install skipped/failed"

  echo "-> Installing OpenFilm skills..."
  npx --yes skills add openfilm/openfilm || warn "OpenFilm skill install skipped/failed"
else
  warn "Skipping npx skill installs (install Node.js 22+ LTS first)."
fi

SKILLS_DIR="${HOME}/.claude/skills"
mkdir -p "$SKILLS_DIR"

clone_if_missing() {
  local repo="$1"
  local dest="$2"
  local label="$3"
  if [[ -d "$dest" ]]; then
    ok "$label already present at $dest"
  elif have git; then
    echo "-> Cloning $label..."
    git clone --depth 1 "$repo" "$dest" || warn "Failed to clone $label"
  else
    warn "git not available; skipping $label"
  fi
}

echo ""
echo "=== Installing Companion Motion & 3D Skills ==="
clone_if_missing "https://github.com/Sunwood-ai-labs/hyperframes-motion-reel-skill.git" \
  "$SKILLS_DIR/hyperframes-motion-reel" "HyperFrames Motion Reel Skill"

clone_if_missing "https://github.com/haidrrrry/claude-remotion-skill.git" \
  "$SKILLS_DIR/claude-remotion-skill" "Claude Remotion Skill"

clone_if_missing "https://github.com/kevinbadi/blender-skills.git" \
  "$SKILLS_DIR/blender-skills" "Blender 3D Skills"

clone_if_missing "https://github.com/nexu-io/openmotion.git" \
  "$SKILLS_DIR/openmotion" "OpenMotion"

echo ""
echo "=== Python Libraries (optional: Manim, OpenCV, Pillow, NumPy) ==="
if have python3; then
  python3 -m pip install --upgrade --quiet numpy pillow opencv-python manim || warn "pip install skipped (no internet or restricted env)"
fi

echo ""
ok "Setup complete! Optional desktop apps (OpenCut, OpenFilm Desktop, Blender 5.x + blender-mcp addon) can be downloaded from their GitHub repos in CREDITS.md."
