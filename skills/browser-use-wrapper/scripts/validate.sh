#!/bin/bash
# Validation script for browser-use-wrapper skill

set -e

SKILL_DIR="$(cd "$(dirname "$0")/.." && pwd)"

echo "=== Validating browser-use-wrapper skill ==="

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
if ! head -10 "$SKILL_DIR/SKILL.md" | grep -q "^name: browser-use-wrapper"; then
    echo "ERROR: Missing or incorrect 'name' in frontmatter"
    exit 1
fi

if ! head -10 "$SKILL_DIR/SKILL.md" | grep -q "^description:"; then
    echo "ERROR: Missing 'description' in frontmatter"
    exit 1
fi

echo "  ✓ Frontmatter valid"

# Check CLI availability
echo "Checking browser-use CLI..."
if ! command -v browser-use &> /dev/null; then
    echo "WARNING: browser-use not found in PATH"
    echo "  Make sure Python Scripts directory is in PATH"
else
    echo "  ✓ browser-use available"
fi

# Check skill directory
echo "Checking browser-use installation..."
if [[ -d "$HOME/.openclaw/skills/browser-use" ]]; then
    echo "  ✓ browser-use found in global skills"
elif [[ -d "$HOME/.openclaw/agents/tech-implementer/skills/browser-use" ]]; then
    echo "  ✓ browser-use found in tech-implementer skills"
else
    echo "WARNING: browser-use not found in expected locations"
fi

echo ""
echo "=== Validation complete ==="
echo "Skill is ready to use!"
