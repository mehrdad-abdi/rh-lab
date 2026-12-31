#!/usr/bin/env bash
# Compile reports/<name>/main.tex to main.pdf with LaTeX in Docker.
set -euo pipefail
name="${1:?usage: bash reports/build.sh <folder>}"
dir="$(cd "$(dirname "$0")/$name" && pwd)"
image="texlive/texlive@sha256:928a50af54860e9b1d16e60baaff96d3ad8249bccdf8af1bbf3bf86b5472649e"  # latest-small, TeX Live 2026
docker run --rm --network none --user "$(id -u):$(id -g)" -e HOME=/tmp -v "$dir:/paper" -w /paper "$image" \
  latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=build main.tex
cp "$dir/build/main.pdf" "$dir/main.pdf"
echo "wrote $dir/main.pdf"
