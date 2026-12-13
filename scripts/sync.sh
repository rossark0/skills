#!/bin/sh
# Copies the latest version of the skills that have their own repo into skills/.
# Those repos are where these skills live (they have the stars and the users);
# this repo carries a copy. Edit there, then run: sh scripts/sync.sh
set -e
cd "$(dirname "$0")/.."
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT

sync() { # sync <repo> <skill> <paths...>
  repo=$1; skill=$2; shift 2
  git clone -q --depth 1 "https://github.com/rossark0/$repo.git" "$tmp/$repo"
  rm -rf "skills/$skill"; mkdir -p "skills/$skill"
  for p in "$@"; do
    mkdir -p "skills/$skill/$(dirname "$p")"
    cp -R "$tmp/$repo/$p" "skills/$skill/$(dirname "$p")/"
  done
  # The README's pictures and videos stay in the skill's own repo: point to them there.
  if [ -f "skills/$skill/README.md" ]; then
    sed -i.bak -E "s#(src=\"|href=\"|\]\()(\./)?(assets/|example\.png|social-preview\.png)#\1https://github.com/rossark0/$repo/raw/main/\3#g" "skills/$skill/README.md"
    # A video opens in GitHub's player, not as a download.
    sed -i.bak -E "s#/raw/main/([^)\"]*\.mp4)#/blob/main/\1#g" "skills/$skill/README.md"
    rm -f "skills/$skill/README.md.bak"
  fi
  echo "synced $skill from rossark0/$repo"
}

# The demo videos stay in the motion repo; the Swift demo files are kept because SKILL.md points to them.
sync rossark-motion-skill rossark-motion-skill SKILL.md MOTION.md templates tools \
  demo/ChefScene.swift demo/Color+Hex.swift demo/GardenScene.swift demo/OrbitScene.swift \
  demo/PhoneMockup.swift demo/RevealScene.swift demo/render.swift
sync rossark-duolingo-character-style rossark-duolingo-character-style SKILL.md README.md reference
sync rossark-particles-drawing rossark-particles-drawing SKILL.md README.md tools
sync rossark-viral-scout rossark-viral-scout SKILL.md README.md references scripts
git status --short skills
