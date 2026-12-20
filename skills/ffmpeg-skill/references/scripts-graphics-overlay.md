# Script reference — graphics, brand, overlay, MCP

Detail file for `scripts.md`. Open for `graphics.py` templates, `brand.json`, `overlay.py` logo/image/text/video layers and chroma key, and the MCP server. Common flags, file-name rules and the time grammar are in `scripts-common.md`; `--help` on the script about to run is the full flag list.

## graphics.py — motion-graphics templates
```
graphics.py INPUT --template lower-third|title|chapter|progress|countdown|bug|sticker|hook|meme
            [--name] [--title] [--subtitle] [--text] [--top] [--bottom] [--duration 3]
            [--from N] [--start S] [--end E] [--position CORNER] [--margin PX] [--platform NAME]
            [--brand brand.json] [--primary RRGGBB] [--scale 1.0] [--lang XX]
            [--wrap phrase|measured] [--text-render auto|ass|drawtext] [--write-ass OUT.ass]
            [--emoji auto|color|png|mono|none] [--emoji-assets DIR] [--emoji-scale 1.0] [--emoji-max 60] [-o OUT]
            [--keep-alpha [--alpha-codec prores4444|qtrle|png|vp9] [--alpha-mode straight|premultiplied] | --drop-alpha]
```

`placement` is the union of the template's box over four instants of its own span, measured on the written size (#547); `touches_edge` says which frame edges it reaches (a bar that is full width by design reaches them too).
`--keep-alpha` draws the template on the input's alpha (a canvas from `background.py --transparent`,
or any alpha clip) and writes it in an alpha line (see `background.py`; ProRes 4444 by default) with
the source's colour tags kept (an RGB input that is neither HDR nor BT.2020, on a ProRes 4444/VP9 line: BT.709 YUV, tagged BT.709): boxes and bars are composited as layers with their alpha, drawtext and
libass (`alpha=1`) draw into the alpha, all at 4:4:4. The `alpha` step checks that the written
stream stores an alpha plane, that no frame's alpha fell below the source's, and that the output
did not go opaque in every frame the source was transparent in. Without `--keep-alpha` on a source
whose alpha is used, the output is opaque and the `alpha` step fails (`alpha_dropped`);
`--drop-alpha` says an opaque output is wanted. `--codec` with `--keep-alpha` is refused.

Since 1.16 a label too wide for the frame is broken into lines by the same phrase-aware wrap
caption.py uses (`--wrap phrase|measured`; see `scripts-caption.md`) instead of running off the edge —
the hook card, the meme lines and the sticker chip. A label that already fits is untouched.

Drawn with drawbox/drawtext/overlay — no PNG assets needed. Sizes scale with
the frame's short side; colours, font and safe margin come from `--brand`.
Lower-third slides in over 0.4 s and out over 0.3 s; title/chapter/bug/sticker fade in and out
over 0.3 s. A `--start`/`--end` window shorter than the two together shares itself between
them (the fades half each, the slide 4:3), so the graphic still leaves faded out or off the frame.
Non-Latin `--name`/`--title`/`--subtitle` text picks a font file by script the
same way `caption.py` does (`--lang XX` disambiguates Han-only text; no font for
the script fails the job). Arabic and Hebrew are already correct through drawtext
on a build with `--enable-libfribidi` (bidi + joining). What drawtext cannot do on
any build is reorder and re-cluster — Devanagari matras, Thai/Lao mark stacking —
because it does not use harfbuzz. Since 1.15 `--text-render auto` (the default)
therefore routes those scripts through libass: the template's geometry is written
as a generated `<output>_gfx.ass` (`--write-ass PATH` names it) and burned with
`ass=`, reported as `text_renderer: "ass"` with `script` and `ass` in the JSON.
Latin/CJK/Arabic frames are pixel-identical to 1.14 (the drawtext command
line is not: since 1.15 every drawn label is passed as `textfile=<tmp>:expansion=none`
rather than `text=`, so a `--dry-run` compared against 1.14 differs by design). `--text-render ass` forces the
route; `--text-render drawtext` with a shaping script is refused by name rather
than rendering a wrong frame. See `references/gotchas.md#fonts-by-script`.
`--emoji*` works as on `caption.py` (`scripts-caption.md`); a template whose text is *only* emoji
and that this machine can draw none of is `kind: input`, because that frame would
be blank. `--emoji none` strips the clusters from the drawn text, and a job whose
emoji would fall to `mode: mono` is routed through libass (which has a font
fallback chain) instead of drawtext (which does not, and would draw an empty box).
A label that is drawn on more than one line (given with newlines, or wrapped to the
frame) goes through libass the same way on FFmpeg 8.0, 8.0.1 and 8.1.0, whose drawtext
draws the font's missing-glyph box at the end of every line but the last (fixed in
8.0.2 and 8.1.1); `--text-render drawtext` keeps drawtext there and warns.

Every drawn label goes to drawtext as `textfile=<path>:expansion=none`. The file
is UTF-8, mode 0600, in a private per-run temp directory created with
`tempfile.mkdtemp()`, written only when the command that names it actually runs
(so `--dry-run` and the ASS route write nothing) and removed when the process
ends. A plan printed by `--dry-run` therefore names a path that does not exist.

All three are usable from a `render.py` project too: a `graphics[]` entry takes `text`, `top`,
`bottom`, `duration`, `margin` and `platform` alongside the older keys.
1.14 adds three social templates: `sticker` (`--text`, a filled chip that pops in at
`--position`), `hook` (`--title --duration 3`, the full-width opening card with a thin progress
bar along the top that empties as the card's time runs out) and `meme` (`--top` / `--bottom`,
upper-case white with a heavy black outline). `--platform NAME` takes each edge's margin from
that destination's safe zone (see "Delivery templates" in `scripts-render.md`), so a sticker stays off TikTok's
like column; `--margin PX` sets all four edges and wins over `--platform`.

## brand.json — one file for fonts, colours, logo, margins
```json
{"font": "Noto Sans CJK JP", "font_file": "fonts/NotoSansCJK-Bold.ttc",
 "colors": {"primary": "FF6A00", "text": "FFFFFF", "outline": "000000", "background": "0B1D2A"},
 "logo": "logo.png", "logo_position": "top-right", "logo_scale": 160, "logo_opacity": 0.9,
 "safe_margin": 48, "lang": "ja",
 "styles": {"caption": {"font": "Noto Sans CJK JP", "size": 28, "colour": "FFFFFF", "box": false, "position": "bottom"}},
 "caption": {"size": 28, "position": "bottom", "animate": "pop", "karaoke": true, "bold": true}}
```
`caption.py --brand`, `overlay.py --brand --logo`, `graphics.py --brand`, and
`"brand": "brand.json"` in a render project. Explicit flags still win.
`styles.caption` (1.12) is the one caption look every project shares —
`{font, size, colour, box, position}`, British or American spelling of colour —
read by `caption.py` and, for `font` and `colour`, by `graphics.py`; it wins
over the older top-level `caption` block where both set the same key, and that
block still carries the burn-in-only defaults (`animate`, `karaoke`, `bold`,
`outline`). `"lang"` is the script hint `--lang` would give. A key no tool
reads is refused, naming it (`loudness`, read by none, gets a note), and a
`font_file` that is not a font is refused where text is drawn with it. When a
user mentions brand guidelines, colours, "our font" or a logo, ask for or
write a brand.json once and reuse it across every output.

## overlay.py — logo, image, title, video picture-in-picture, chroma key
```
overlay.py INPUT --image PNG [--scale W | --scale-percent P] | --text "..." [--font-file F.ttf] [--font-size N] [--box]
                  [--emoji auto|mono|none] [--emoji-assets DIR]
                  | --video CLIP [--chromakey COLOR [--chromakey-similarity 0-1] [--chromakey-blend 0-1]]
                    [--place SRC_START-SRC_END@AT ...]
           [--position top-right|bottom-left|center|X,Y] [--margin N] [--platform NAME] [--start T] [--end T] [--fade S] [--opacity 0-1] [-o OUT]
           [--keep-alpha [--alpha-codec prores4444|qtrle|png|vp9] [--alpha-mode straight|premultiplied] | --drop-alpha]
```

The result's `placement` is the box the layer landed in, `{x, y, width, height, frame_width, frame_height, touches_edge}`, measured by rendering the same filter graph over a black and a white frame of the written size at the end of the fade-in (#547): `touches_edge` names the frame edges it reaches. `rendered_placement` leaves `unverified` when it is measured.
`--keep-alpha` composites onto the input's alpha (a `background.py --transparent` canvas or an alpha
clip) and writes the result in an alpha line with the source's tags kept (an RGB input that is neither HDR nor BT.2020, on a
ProRes 4444/VP9 line: BT.709 YUV, tagged BT.709), checked as
`graphics.py --keep-alpha` is. A `--video` layer with alpha keeps it: VP9 with alpha (`export.py
--preset vp9-alpha`) is decoded with libvpx-vp9 (FFmpeg's own VP9 decoder drops the alpha), and an
RGB layer (qtrle, PNG in .mov, e.g. a `graphics.py --keep-alpha` element) is converted to BT.709 with
its alpha plane. Before, both covered the picture as an opaque rectangle. Without
`--keep-alpha` on an input whose alpha is used, the `alpha` step fails (`alpha_dropped`) unless
`--drop-alpha` is given.
`--platform NAME` (1.14) takes each edge's margin from that destination's safe zone
(`scripts/_platforms.py`), so a template's top-left logo clears TikTok's status bar instead of
sitting 24 px into it; an explicit `--margin` (or a brand `safe_margin`) wins.
`--scale-percent` and those margins use the displayed frame width and height:
a 90° or 270° rotation swaps the stored size, which is the frame the overlay
is composited on.
Alpha in PNGs is respected. Fades apply to the overlay only; the video keeps
playing. `--scale` / `--scale-percent` set the width of an image, logo or
`--video` layer. They are refused with `--text`: text size is `--font-size`.
`--video` composites a second video as a picture-in-picture layer
(same position/scale/opacity/time-range knobs as `--image`); only the main
input's audio is kept, the PiP layer's own audio is dropped. `--chromakey`
(with `--video`) keys out that colour first for green-screen compositing.

`--place SRC_START-SRC_END@AT` (with `--video`, repeatable) shows only that range
of the layer, starting at `AT` on the main timeline; outside its placed ranges
the layer is hidden and the main picture is untouched. One pass lays several
pieces of one layer at their own times -- e.g. graphics rendered back to back
(only the seconds that have graphics) and placed where each belongs:
`--video cues.mov --position 0,0 --margin 0 --place 0-2.5@12 --place 2.5-6@40`.
An `hh:mm:ss:ff` timecode counts the layer's frames in `SRC_START-SRC_END` and
the main video's in `AT` (an `@fps` suffix names the rate explicitly).
Refused (`kind: input`): a range that ends before it starts, negative times,
two pieces overlapping on the main timeline, a range past the layer's last
picture (by more than half a frame), a
piece starting after the main video ends, `--place` without `--video`, and
`--place` with `--start`/`--end`/`--fade` (the placements already say when).

`--fade S` fades the overlay in at `--start` (or 0); the fade-out happens
only at `--end`, so a logo with no `--end` stays to the last frame.

Since 1.15 the drawn text goes to drawtext in a **file** (`textfile=`,
`expansion=none`), so `'` and `%` survive verbatim — `--text "it's 100% done"`
used to lose both. `overlay.py` still draws through drawtext, which cannot shape
Devanagari/Thai-class scripts and cannot load a colour emoji font: a shaping
script is refused by name pointing at `caption.py`/`graphics.py`, and
`--emoji png|color` is refused the same way (`--emoji mono`, the default here,
draws whatever glyph the text font has; `--emoji none` strips them).
A multi-line `--text` is one block: the lines are left-aligned and the block is
placed by `--position`. FFmpeg 8.0, 8.0.1 and 8.1.0 draw the font's missing-glyph box
at each line break, so on those releases each line gets its own drawtext at the
place the block puts it (measured by one drawtext run on a generated frame, also
under `--dry-run`); the picture is the one a fixed release draws.

## MCP server — the toolkit for any MCP client
`python3 mcp/server.py` speaks MCP over stdio; each script is a tool taking
named args (flags without dashes, underscores for hyphens) or `argv`. Config
for Claude Desktop / Claude Code:
`{"mcpServers": {"ffmpeg-skill": {"command": "python3", "args": ["~/.claude/skills/ffmpeg-skill/mcp/server.py"]}}}`.
Inside this skill, call the scripts directly; the server is for other hosts.

