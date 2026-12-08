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
  echo "synced $skill from rossark0/$repo"
}

# The demo videos stay in the motion repo; the Swift demo files are kept because SKILL.md points to them.
sync rossark-motion-skill rossark-motion-skill SKILL.md MOTION.md templates tools \
  demo/ChefScene.swift demo/Color+Hex.swift demo/GardenScene.swift demo/OrbitScene.swift \
  demo/PhoneMockup.swift demo/RevealScene.swift demo/render.swift
sync duolingo-character-style-skill duolingo-character-style SKILL.md reference
sync rossark-minimal-visual-explainer rossark-minimal-visual-explainer SKILL.md assets scripts
sync rossark-particles-drawing rossark-particles-drawing SKILL.md tools
git status --short skills
