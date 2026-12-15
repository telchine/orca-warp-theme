# Warp Theme for Orca

Warp's default **Dark** terminal colours and its **Hack** font, for Orca's terminal.

## Use

1. Install the plugin in Orca from this repository.
2. Settings → Terminal: pick **Warp Dark** as the dark theme and **Hack** as the font (13pt matches Warp).

## Colours

| | black | red | green | yellow | blue | magenta | cyan | white |
|---|---|---|---|---|---|---|---|---|
| normal | `#121212` | `#ba675a` | `#76c48f` | `#c2a465` | `#6184c2` | `#b95da5` | `#76c4c2` | `#eeedeb` |
| bright | `#292929` | `#c13d2c` | `#4c9e61` | `#dba33e` | `#2a57b2` | `#983f84` | `#609789` | `#ffffff` |

Background `#1e2022`, text `#e6eef4`, cursor `#7595b1`, selection `#333d45`. Measured from Warp's built-in Dark theme.

## Develop

```sh
orca plugin validate .
orca plugin dev watch .
```

## Licences

The plugin is MIT. Hack is MIT and Bitstream Vera licensed; see `fonts/HACK-LICENSE.md`.
