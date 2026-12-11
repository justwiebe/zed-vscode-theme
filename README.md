# VS Code Look for Zed

Makes Zed look like VS Code: the Dark 2026 theme, Seti file icons, and green YAML keys.

## Install

1. `git clone` this repo.
2. In Zed: command palette → **zed: install dev extension** → pick the folder.
3. Add to `~/.config/zed/settings.json` (cmd-, ):

```jsonc
"theme": { "mode": "dark", "light": "One Light", "dark": "VS Code Dark 2026" },
"icon_theme": "Seti (VS Code)",
"base_keymap": "VSCode",
"tabs": { "file_icons": true },
"colorize_brackets": true,
"buffer_font_family": "Menlo",
"buffer_line_height": { "custom": 1.5 },
"ui_font_family": ".SystemUIFont",
"minimap": { "show": "always" },
"current_line_highlight": "line",
"file_types": { "YAML (VS Code)": ["yml", "yaml"] },
"languages": {
  "Ruby": {
    "semantic_tokens": "combined",
    "language_servers": ["ruby-lsp", "!solargraph", "!rubocop", "!sorbet", "!steep", "!kanayago", "!fuzzy-ruby-server", "!typeprof"]
  }
}
```

Ruby needs the **Ruby** extension and `gem install ruby-lsp`.
The `file_types` line turns off Zed's YAML language server for `.yml` files; drop it to keep that and have blue YAML keys.

## Rebuilding the icons

`uv run --with fonttools python build.py` regenerates `icons/` from the copy of VS Code in `/Applications`. Seti icons are MIT, see `SETI-LICENSE.txt`.
