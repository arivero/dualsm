#!/usr/bin/env bash
# Build one note: scripts/build_pdf.sh papers/NAME.md [output.pdf]
# The Markdown file is the source. The intermediate LaTeX is not kept.
set -euo pipefail
if [[ $# -lt 1 || $# -gt 2 || $1 != *.md || ${2:-output.pdf} != *.pdf ]]; then
    echo "Usage: $0 papers/NAME.md [output.pdf]" >&2
    exit 2
fi
src=$1
out=${2:-${src%.md}.pdf}
if [[ $# == 1 && $src == */neutron-supercharges/README.md ]]; then
    out=${src%/*}/neutron-supercharges.pdf
fi
format=markdown+tex_math_dollars+pipe_tables+gfm_auto_identifiers
if [[ $(head -n1 "$src") == --- ]]; then
    title=$(sed -n 's/^title: *//p' "$src" | head -n1)
else
    format+=-yaml_metadata_block
    title=$(grep -m1 '^# ' "$src")
fi
title=$(printf '%s\n' "$title" | sed -e 's/^# *//' -e 's/\$[^$]*\$//g' -e 's/[&%#_{}~^\\]/ /g')
scratch=$(mktemp -d)
trap 'rm -f "$scratch/header.tex" "$scratch/links.lua"; rmdir "$scratch"' EXIT
cat > "$scratch/header.tex" <<TEX
\usepackage{fancyhdr,microtype,etoolbox}
\providecommand{\lt}{<}
\providecommand{\gt}{>}
\setlength{\headheight}{15pt}
\pagestyle{fancy}\fancyhf{}
\fancyhead[L]{\small\itshape $title}\fancyhead[R]{\small\thepage}
\renewcommand{\headrulewidth}{0.3pt}
\AtBeginEnvironment{longtable}{\small\setlength{\tabcolsep}{4pt}}
\setlength{\emergencystretch}{3em}
\raggedbottom
TEX
# Relative links in a downloaded PDF should still open the source or script.
root=$(realpath "$(dirname "$0")/..")
NOTE_DIR=$(realpath --relative-to="$root" "$(dirname "$src")")
export NOTE_DIR
cat > "$scratch/links.lua" <<'LUA'
function Link(link)
  if not link.target:match('^[#/]') and not link.target:match('^%a[%w+.-]*:') then
    local path = pandoc.path.normalize(os.getenv('NOTE_DIR') .. '/' .. link.target)
    if not path:match('^%.%./') then
      link.target = 'https://github.com/arivero/dualsm/blob/master/' .. path
    end
  end
  return link
end
LUA
pandoc "$src" -f "$format" \
  -o "$out" --pdf-engine=xelatex --resource-path="$(dirname "$src")" \
  -H "$scratch/header.tex" --lua-filter="$scratch/links.lua" \
  -V documentclass=article -V papersize=a4 -V fontsize=11pt -V geometry:margin=23mm \
  -V colorlinks=true --metadata pagetitle="$title"
