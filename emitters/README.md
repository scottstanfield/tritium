# Emitters

One script per app port this fork actually uses day to day. Each reads the
generator's own published output (`tritium-<variant>.json` in the repo
root) rather than `tritium.py` internals, so they're consumers of the
palette like any third-party port would be — run `python3 ../tritium.py`
first if the JSON files are stale.

Run all of them with `python3 run_all.py`, or individually:

```sh
python3 ghostty.py
python3 lightline.py
python3 nvim.py
```

## `ghostty.py`

Writes `../ghostty/tritium-{dark,black,light,white}` in Ghostty's native
theme format (`palette = N=#hex` × 16, plus background/foreground/cursor/
selection). No extension, matching Ghostty's own bundled theme files
(`Selenized Dark`, `Selenized Black`, …).

## `lightline.py`

Writes `../nvim/autoload/lightline/colorscheme/tritium_{dark,black,light,white}.vim`,
following itchyny's own format (hex + ANSI-index pairs, as in his
`selenized_*.vim` files) so these drop into a lightline install exactly
like the existing bundled schemes.

**Why this exists instead of pointing lightline at the existing
`selenized_*` schemes directly:** two reasons.

1. lightline always resolves through the `gui*` (hex) side when
   `termguicolors` is on — its `16color.vim` theme hardcodes web-standard
   hex beside each ANSI index (`['#0000ff', 12]`) and measurably resolves
   to literal `guibg=#0000ff`, not whatever blue the terminal is actually
   showing. So there's no way to make lightline "just follow the
   terminal" the way the background transparency trick works for the
   editor body — the statusline needs real hex from *somewhere*, and the
   ANSI index in these files is cosmetic metadata, not something lightline
   uses to pick a color at runtime.
2. Given that, the choice is whose hex: Jan Warchoł's original Selenized
   values (via the bundled `selenized_black`/`selenized_white` themes,
   which do work) or this fork's OKLCH-rederived ones. They differ
   slightly (e.g. dark red `#fa5750` upstream vs this fork's rederived
   value) — visible as a seam between the statusline and the buffer if
   the two don't match. Emitting from the same palette as the buffer
   removes that seam.

## `nvim.py`

Writes `../nvim/colors/tritium.lua` — one colorscheme file, all four
variants. The highlight-group structure (which groups exist, what links to
what) is carried over from `calind/selenized.nvim`, which already has a
broad, well-tuned set for treesitter/LSP/nvim-cmp/gitsigns; what's
generated here is the *data* driving it.

Three decisions baked into the template, not re-derived per variant:

- **Transparent background.** `Normal`/`NormalNC`/`SignColumn`/`LineNr`/
  `FoldColumn`/`EndOfBuffer` all clear their `bg`, so the terminal's own
  background shows through and the editor always matches whichever Ghostty
  theme is active — including variants this file's *accent* colors aren't
  separately tuned for (dark's accents stand in for black, light's for
  white). This is what fixes the mismatch that motivated this fork:
  `calind/selenized.nvim` only ever had dark+light tables, so its opaque
  background disagreed with a Black or White terminal in both directions.
- **Magenta cursor.** `Cursor` is pinned to the palette's `magenta` with
  `reverse = false` explicit (the upstream colorscheme this is based on
  sets `reverse = true`, which silently overrides any fg/bg you set).
  Because it's set directly inside `highlights()` rather than as a
  separate post-load override, it regenerates correctly on every
  `:colorscheme tritium` call — including a live background flip — with
  no extra hook needed.
- **Italic comments.** Same reasoning: `Comment` sets `italic = true`
  inside the main highlight table, so it can't be lost to highlight-group
  clearing the way a bolted-on `highlight Comment cterm=italic` command
  sourced once at startup can.

Variant selection: `vim.g.tritium_variant` (`'dark'|'black'|'light'|'white'`)
overrides when set; otherwise `&background` maps `dark`→`black`,
`light`→`white` — matching a Ghostty config that shows Black/White, not
plain Selenized Dark/Light. Re-run `:colorscheme tritium` after changing
either to repaint.
