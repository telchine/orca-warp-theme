<p align="center">
  <img src=".github/assets/banner.png" width="100%" alt="warp theme. A blueprint drawing sheet: Warp Dark's sixteen terminal colours drafted as a ring of segments around a small terminal window set in Hack. Notes: 1. Install the plugin. 2. Pick Warp Dark. 3. Pick Hack, 13 pt. 4. Keep working.">
</p>

<p align="center">
  <a href="LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-1b3a82?style=flat-square&labelColor=0f2557"></a>
  <img alt="Orca 1.4.253 or later" src="https://img.shields.io/badge/orca-%E2%89%A51.4.253-1b3a82?style=flat-square&labelColor=0f2557">
  <img alt="Content only, no code" src="https://img.shields.io/badge/plugin-content%20only-1b3a82?style=flat-square&labelColor=0f2557">
  <img alt="Font: Hack" src="https://img.shields.io/badge/font-Hack-1b3a82?style=flat-square&labelColor=0f2557">
</p>

<p align="center">
  <a href="#install"><b>Install</b></a> ·
  <a href="#the-colours"><b>Colours</b></a> ·
  <a href="#whats-inside"><b>What's inside</b></a> ·
  <a href="#develop"><b>Develop</b></a>
</p>

<br>

Warp's default **Dark** terminal colours and its **Hack** font, for [Orca](https://github.com/stablyai/orca)'s terminal. Every value is measured from Warp's built-in Dark theme, not eyeballed, so a terminal in Orca looks like the one you left in Warp.

<p align="center">
  <img src=".github/assets/terminal.png" width="100%" alt="Fig. 2: a zsh session in Warp Dark, set in Hack. git log with yellow hashes and green and red branch names, a git diff stat in green and red, ls with blue folders, and a test run with green ticks and a bright red failure. Callouts name the selection #333d45, text #e6eef4, background #1e2022, bright red #c13d2c and cursor #7595b1.">
</p>

## Install

```sh
orca plugin install telchine/orca-warp-theme
```

Then **Settings → Terminal**:

1. Dark theme: **Warp Dark**.
2. Font: **Hack**, at **13 pt** to match Warp.

It's a content-only plugin (a theme and a font, no code), so Orca installs and enables it without asking for approval.

## The colours

<p align="center">
  <img src=".github/assets/palette.png" width="100%" alt="Fig. 3: the ANSI palette as swatches. Normal: black #121212, red #ba675a, green #76c48f, yellow #c2a465, blue #6184c2, magenta #b95da5, cyan #76c4c2, white #eeedeb. Bright: #292929, #c13d2c, #4c9e61, #dba33e, #2a57b2, #983f84, #609789, #ffffff. Background #1e2022, text #e6eef4, cursor #7595b1, selection #333d45.">
</p>

The same values as text, for copying:

| | black | red | green | yellow | blue | magenta | cyan | white |
|---|---|---|---|---|---|---|---|---|
| normal | `#121212` | `#ba675a` | `#76c48f` | `#c2a465` | `#6184c2` | `#b95da5` | `#76c4c2` | `#eeedeb` |
| bright | `#292929` | `#c13d2c` | `#4c9e61` | `#dba33e` | `#2a57b2` | `#983f84` | `#609789` | `#ffffff` |

Background `#1e2022` · text `#e6eef4` · cursor `#7595b1` · selection `#333d45`.

## What's inside

| File | What it is |
| --- | --- |
| `orca-plugin.json` | The manifest: one terminal theme, one font family. |
| `terminal/warp-dark.json` | The palette above. The only place the colours live. |
| `fonts/hack-*.woff2` | Hack in regular, bold, italic and bold italic. |
| `.github/assets/draw.py` | Draws the three sheets in this README, reading the colours from `terminal/warp-dark.json` and setting the terminal in the bundled Hack. |

## Develop

```sh
orca plugin validate .   # the manifest, the way Orca will load it
orca plugin dev watch .  # load the folder and reload on every save
```

After changing a colour, redraw the README sheets (needs Chrome and the [Geist](https://vercel.com/font) woff2 files):

```sh
python3 .github/assets/draw.py Geist.woff2 GeistMono.woff2
```

## Licences

The plugin is MIT. Hack is MIT and Bitstream Vera licensed; see [`fonts/HACK-LICENSE.md`](fonts/HACK-LICENSE.md).
