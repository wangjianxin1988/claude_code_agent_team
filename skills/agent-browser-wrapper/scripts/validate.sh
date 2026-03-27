#!/bin/bash
# Validation script for agent-browser-wrapper skill

set -e

SKILL_DIR="$(cd "$(dirname "$0")/.." && pwd)"

echo "=== Validating agent-browser-wrapper skill ==="

# Check required files
echo "Checking required files..."
required_files=(
    "SKILL.md"
    "references/usage-patterns.md"
)

for file in "${required_files[@]}"; do
    if [[ ! -f "$SKILL_DIR/$file" ]]; then
        echo "ERROR: Missing required file: $file"
        exit 1
    fi
    echo "  ✓ $file"
done

# Check frontmatter
echo "Checking SKILL.md frontmatter..."
if ! head -10 "$SKILL_DIR/SKILL.md" | grep -q "^name: agent-browser-wrapper"; then
    echo "ERROR: Missing or incorrect 'name' in frontmatter"
    exit 1
fi

if ! head -10 "$SKILL_DIR/SKILL.md" | grep -q "^description:"; then
    echo "ERROR: Missing 'description' in frontmatter"
    exit 1
fi

echo "  ✓ Frontmatter valid"

# Check CLI availability
echo "Checking agent-browser CLI..."
if ! command -v npx &> /dev/null; then
    echo "WARNING: npx not found in PATH"
else
    echo "  ✓ npx available"
fi

# Check skill directory
echo "Checking agent-browser installation..."
if [[ -d "$HOME/.openclaw/skills/agent-browser" ]]; then
    echo "  ✓ agent-browser found in global skills"
elif [[ -d "$HOME/.openclaw/agents/tech-implementer/skills/agent-browser" ]]; then
    echo "  ✓ agent-browser found in tech-implementer skills"
else
    echo "WARNING: agent-browser not found in expected locations"
fi

echo ""
echo "=== Validation complete ==="
echo "Skill is ready to use!"
