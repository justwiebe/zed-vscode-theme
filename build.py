# Builds a Zed icon theme from VS Code's bundled Seti font + mapping.
import json, sys
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

SRC = Path("/Applications/Visual Studio Code.app/Contents/Resources/app/extensions/theme-seti/icons")
OUT = Path(__file__).parent
j = json.load(open(SRC / "vs-seti-icon-theme.json"))
font = TTFont(SRC / "seti.woff")
gs, cmap = font.getGlyphSet(), font.getBestCmap()
upm = font["head"].unitsPerEm
asc = font["hhea"].ascent

# VS Code languageIds -> file suffixes Zed can match on.
LANG = {"ruby":["rb","rake","gemspec","ru"],"javascript":["js","mjs","cjs"],"typescript":["ts","mts","cts"],
 "javascriptreact":["jsx"],"typescriptreact":["tsx"],"python":["py","pyi"],"json":["json"],"jsonc":["jsonc"],
 "yaml":["yml","yaml"],"markdown":["md","markdown"],"html":["html","htm"],"css":["css"],"scss":["scss"],
 "less":["less"],"shellscript":["sh","bash","zsh"],"go":["go"],"rust":["rs"],"java":["java"],"c":["c","h"],
 "cpp":["cpp","cc","hpp","cxx"],"csharp":["cs"],"php":["php"],"sql":["sql"],"xml":["xml"],"swift":["swift"],
 "lua":["lua"],"perl":["pl","pm"],"erb":["erb"],"haml":["haml"],"slim":["slim"],"dockerfile":["dockerfile"],
 "makefile":["mk"],"bat":["bat","cmd"],"powershell":["ps1"],"coffeescript":["coffee"],"clojure":["clj","cljs"],
 "dart":["dart"],"elixir":["ex","exs"],"elm":["elm"],"r":["r"],"julia":["jl"],"kotlin":["kt","kts"],
 "scala":["scala"],"vue":["vue"],"svelte":["svelte"],"handlebars":["hbs"],"properties":["properties"],
 "ini":["ini"],"toml":["toml"],"graphql":["graphql","gql"],"plaintext":["txt"],"log":["log"],"groovy":["groovy"],
 "fsharp":["fs","fsx"],"haskell":["hs"],"ocaml":["ml"],"terraform":["tf"],"zig":["zig"]}

def svg(char, color):
    g = cmap[ord(char)]
    pen = SVGPathPen(gs)
    gs[g].draw(TransformPen(pen, (1, 0, 0, -1, 0, asc)))
    w = gs[g].width or upm  # ponytail: 150% crop mirrors VS Code's font size, tweak here if off
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{w/6:g} {upm/6:g} {w/1.5:g} {upm/1.5:g}"><path fill="{color}" d="{pen.getCommands()}"/></svg>'

icons = {}
for name, d in j["iconDefinitions"].items():
    if name.endswith("_light"): continue
    ch = chr(int(d["fontCharacter"].lstrip("\\"), 16))
    (OUT / "icons" / f"{name}.svg").write_text(svg(ch, d.get("fontColor", "#d4d7d6")))
    icons[name] = {"path": f"./icons/{name}.svg"}
# VS Code shows folders as a bare chevron (codicon chevron-right/down).
chev = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 16 16"><path fill="none" stroke="#cccccc" stroke-width="1.1" d="{}"/></svg>'
(OUT / "icons" / "_chevron_right.svg").write_text(chev.format("M6 3.5l4.5 4.5L6 12.5"))
(OUT / "icons" / "_chevron_down.svg").write_text(chev.format("M3.5 6l4.5 4.5L12.5 6"))

suffixes = {}
for lang, key in j["languageIds"].items():
    for ext in LANG.get(lang, []): suffixes[ext] = key
suffixes.update(j["fileExtensions"])  # explicit extensions win
stems = dict(j["fileNames"])
stems.update({"Dockerfile": "_docker", "Makefile": "_makefile", "Gemfile": "_ruby", "Rakefile": "_ruby"})
stems = {k: v for k, v in stems.items() if v in icons}
suffixes = {k: v for k, v in suffixes.items() if v in icons}

theme = {
  "$schema": "https://zed.dev/schema/icon_themes/v0.3.0.json",
  "name": "Seti (VS Code)", "author": "Jesse Weed (Seti), converted from VS Code",
  "themes": [{
    "name": "Seti (VS Code)", "appearance": "dark",
    "directory_icons": {"collapsed": "./icons/_chevron_right.svg", "expanded": "./icons/_chevron_down.svg"},
    "file_stems": stems, "file_suffixes": suffixes,
    "file_icons": {**icons, "default": icons[j["file"]]},
  }]}
# Zed's lookup: file_stems/file_suffixes map to keys in file_icons; "default" is the fallback.
json.dump(theme, open(OUT / "icon_themes" / "seti.json", "w"), indent=1)
print(len(icons), "icons,", len(suffixes), "suffixes,", len(stems), "names")
