# Verify

Look at the figure as a demanding reviewer would, before anyone else does. Rendering is cheap; guessing is expensive.

Both scripts start Chrome with WebGL on (`--enable-unsafe-swiftshader --ignore-gpu-blocklist`), so shaders show in stills too; use `drive.mjs` for anything timed or slowed. `--theme` only emulates `prefers-color-scheme`, which kit pages ignore (theme is built in, `data-theme` on `<body>`): to check light, build `--light` and drive the `-light.html` file. Read every PNG you make.

## Capture
`scripts/capture.mjs` starts its own headless Chrome (set `CHROME_PATH` if it can't find one), loads a file or URL, and clips to `.iso-plate` by default. It also prints the readout, any console errors or exceptions, and whether the page scrolls sideways.

```sh
node scripts/capture.mjs page.html --out shots/desk.png                         # desktop 1440, dpr 2
node scripts/capture.mjs page.html --out shots/phone.png --width 390            # phone
node scripts/capture.mjs page.html --out shots/tour.png --times 1200,2400,3600  # motion: extra shots over time
node scripts/capture.mjs page.html --out shots/joint.png --zoom 200,80,220,170  # close-up at 4x, in card px
node scripts/capture.mjs page.html --out shots/still.png --reduced              # reduced motion
node scripts/capture.mjs http://localhost:3000/docs --select "figure:nth-of-type(3) .iso-plate"   # one figure on a dev-server page
```
`--select` takes any CSS selector; by default it clips to the first `.iso-plate`. Each `--times` delay counts from the first shot, so `1200,2400,3600` shoots at about 1.2, 2.4 and 3.6 s after it (a capture takes 60–200 ms, so delays closer together than that run late), saved as `name-<ms>.png`. `--key` sends the same key codes as `drive.mjs` (`7` as `Digit7`, `.` as `Period`; write a comma as `Comma`, since the list is comma separated). Other options: `--hover fx,fy`, `--height` (1000), `--scale` (2), `--wait` (2500 ms before the first shot), `--zoom-scale` (4), `--theme`.

## Drive
`scripts/drive.mjs` runs a scripted headless-Chrome session: sequences (hover, click, type, wait for a phase), slowed contact sheets that catch pops, the no-WebGL fallback. It prints the readout after each shot, then console errors and exceptions.

```sh
node scripts/drive.mjs page.html '[["wait",1500],["move",".rt-stage",0.7,0.4],["wait",600],["shot","shots/hover.png"]]'
node scripts/drive.mjs page.html --actions steps.json --height 1300
node scripts/drive.mjs page.html --actions steps.json --no-webgl
node scripts/drive.mjs page-light.html --actions steps.json --preload slow.js
```
Options: `--width` (1440), `--height` (1100), `--scale` (1), `--reduced`, `--theme`, `--no-webgl` (`getContext("webgl"/"webgl2")` returns `null`, for the SVG fallback), `--preload file.js` (runs before the page's scripts: counters, stubs, hooks, `window.__driveSpeed=0.04` for slow from frame one), `--actions file.json`. Selectors default to the first `.iso-plate`; fractions run 0..1 across it.

Full action table (`scroll`…`lines`) and traps — sheet spacing, slow mode not slowing timers, phase waits, `null` selectors, JSON quoting, module scope — are in `verify-drive.md`; read it before slowing time or dragging.

## Line ends
The audit sees recorded shapes, never line markup, so it can't see a seam, rule, rib or tick that stops in the middle of a face. `scripts/lines.mjs` checks the drawing itself, in headless Chrome:

```sh
node scripts/lines.mjs page.html --out shots/lines.png
node scripts/lines.mjs page-light.html --out shots/lines-light.png --reduced
node scripts/drive.mjs page.html '[["key"," "],["wait",2000],["lines","shots/lines-apart.png"]]'
```
```
line ends: 3 of 1148 ends on 295 lines float
  iso-line faint in it k -0.080  end  7.25 px from anything   at card 507.4,407.2   length 75.7   d M392.1 381.7L507.4 407.2…
```
Every open subpath of every `.iso-line` (seams, grooves, ribs from `fadedSvg`, rule lines, ticks, needles, pointers, wires) must end within 1 viewBox px of another stroke, a dot or an outline, or under a fill painted after it. A short mark (up to 7 px: a tick) needs one end rooted within 2 px; both floating fails. Kit outlines, creases, bevels, tube edges and `fadeLineSvg` ramp ends aren't checked. `lineSvg(d, { free: true })` (or `"start"`, `"end"`) marks an end meant to stop — printed-text rule lines, a needle's tail, a pointer's tip — and nothing else. Each floating end prints in card px (ready for `capture.mjs --zoom`) with the start of its `d`; `--out` rings them on a 2× shot. Run both themes, every resting pose, until it prints 0:

| You see | Fix |
|---|---|
| A seam or weld line on a box inset from the corners | `k.sideSeam(plan, z, P, steps)` as the slab's `inner`: it wraps the corners and ends on the silhouette (`craft.md`, section 3). |
| A stiffener or panel line on one face, inset at both ends | Run it edge to edge: from the face's bottom to its top, or from end to end. |
| Ribs that stop short of their seams | `ribsOf(…, { seams: true })`, or `s0`, `s1` on the band's ends. |
| Ticks floating on a bare plate or hanging below an edge | Put them on a ruler strip, rooted on its edge (`topTicks` `edge`, `sideTicks` `top` on the face's top edge). |
| Vent or grille lines | Closed slots: a thin rounded outline, not a line. |
| A line that runs under a part and stops just past it | Draw it before the part, full length, and let the part hide it. |
| Rule lines on a label plate | `free: true`. They stand for text. |

## Audit
Screenshots catch what you think to look at; pipes, cables and round parts also need geometry checked — a cable through a duct is invisible at 1×, obvious at 4×. Wire `kit/audit.mjs` into the build (`kit.md`, section 12): helpers into one `A.recorder(P, { order, spring })`, then `A.settle(R, P)` and `A.auditOrExit(R, P)`; run `node examples/raptor-engine/build.mjs --audit`.

It prints `audit passed` or `audit failed: n problems`, exiting non-zero on any failure. Every line counts, including mid-flight and `items with no shape`, except two read-only lists: `in passing` and `free ends apart`. Depth order and pass-through (tube against everything, solid against solid) are checked on the same replayed frames: springs opening and closing until they settle, reversals 8 ms either side of each stagger boundary (`reversalsOf`), and the prefix states (`prefixStates`); depth uses every fourth frame. Sample output and every line's meaning and fix are in `verify-audit.md`.

A zero audit is necessary, not sufficient: it can't see a seam, a staircase or a texture that stops, and it only checks what you recorded. A stand-in shape that silences it is a bug, which is why it fails one. Run the line check, then look.

## Orbit (3D figures)
A figure with turning groups (`references/3d.md`) adds the orbit audit and the browser checks. Run them on the light page and the dark page; the full command set is in `verify-audit.md`.

**Time.** A 28-part figure (one turn, hinge, clip) took 85 s quick, 17 minutes full — past a 10-minute shell timeout, so run full in the background (`node build.mjs --light --audit > audit.txt 2>&1 &`). Quick undersamples (`continuity` 100 halving candidates, not 800; order scan a tenth of the states): it guides, only full `turn audit passed` counts. `--only` ends `turn audit partial`, never `passed`.

**States.** Each turn group is swept at 0.3° (order) and 0.05° (continuity), plus 2000 random states and every order-change event ± 0.001°; motion clips (`clips: [{ name, at(t), from, to, frame }]`) are walked frame by frame. Free and hinge groups are proved only on the states you give, so give every clip, at several turn angles. Its lines (`separation`, `unseparated`, `cycles`, `forced`, `swaps`, `layers`, `rigid`, `swept`, `posed`, `folds`, `self`, `crowding`, `endon`, `coverage`, `depth`, `continuity`) each have a planted fault that fails them; `3d.md`, section 13, has each failure and fix.

**Browser checks** (each runs its control first; a control that doesn't fail means the check is broken):
- `--order`: the recorded shapes in a WebGL z-buffer against the DOM's fills: 0 live pairs with 4+ interior pixels at every angle and clip state.
- `--pops`: first difference at every degree (θ → θ + 0.02°) and second difference at 0.1° over a full turn: 0 surviving regions, 0 cores of 6+ px. Read the 1–5 px cores it lists.
- `--lines`: 0 floating ends at 24 angles.
- `--perf`: the budgets in `3d.md`, section 15, at 1440 and at 390 with 4× CPU.

**Orbit sheets.** 0–345° at 15°, 0.1° steps across the three largest order changes (audit: "order changes"), every clip slowed (`["slow", 0.05]`). Read for spider angles, parts vanishing behind others, lines ending on another part's outline.

### Checklist for 3D figures
- [ ] `turn audit passed` with the full state set (not `--quick`, not `--only`), clips included.
- [ ] `--order` on `--states` for every hinge and clip, `--pops` on a 0.02° path for every hinge (`3d.md`, section 14).
- [ ] `turn-check` order, pops and lines at 0, fidelity passed, every control failing as designed.
- [ ] Orbit sheets read at 15°; 8× crops of every knuckle, crossing and texture end at 8 angles, light and dark.
- [ ] Materials read as metal on the light page: highlight bands move with the turn, nothing pops at a tone crossfade.
- [ ] Every shader anchored to its group follows it at 0.1° steps; world effects don't turn; ink stops at occluding strokes (8× crop where a cover mask meets a part).
- [ ] Budgets measured at 1440 and 390 × 4, with the half-rate lever if a dense figure needs it.

## Close-ups
The owner found the Raptor's faults on a light-theme close-up: cables over the main duct, a stepped bell, bolt rows stopping dead. Shoot that close-up yourself, everywhere, first.

1. **Build both themes** (`node build.mjs`, `node build.mjs --light`) and list the junctions: every flange, tee, elbow, ball joint, clamp, valve, bellows, band, saddle pad and crossing; every curved body (bells, throats, domes, cones, valve bulges, balls) and `bandsOf` band joint; every place a texture ends. On flat parts too: seams, welds, stiffeners and trim on box faces (reach both corners?), tick/mark rows (on a ruler strip?), rib rows' two ends, textured hoses at chunk joints and ferrules, sliding rods (rest, mid-stroke, full stroke), windows/screens with text or shader content.
2. **Shoot each area at 4× in both themes, assembled.** `--zoom x,y,w,h` takes a region in card px and scales it by `--zoom-scale` (4):
   ```sh
   node scripts/capture.mjs page.html --out shots/joint-dark.png --zoom 200,80,220,170
   node scripts/capture.mjs page-light.html --out shots/joint-light.png --zoom 200,80,220,170
   ```
3. **And apart**, if it comes apart: drive there, wait for rest, shoot at scale 4. The Raptor toggles on Space; its readout starts `apart ·` only when every spring has arrived:
   ```json
   [["key", " "], ["until", "document.querySelector('[data-readout]').textContent.startsWith('apart')"], ["wait", 400],
    ["shot", "shots/apart-joint.png", null, 4, [200, 80, 220, 170]]]
   ```
   run with `node scripts/drive.mjs page.html --actions apart.json`, then again on `page-light.html`.
4. **Look at each PNG, in this order:** a line running through or into something; a crossing whose nearer line is drawn behind; a bend, end or clamp on another line's outline; a flange off or sunk into its port; stepping tone blocks, scallops or a pale wedge on a curved surface; a band ending on a straight cut; ribs, dots or rule lines stopping mid-surface; a hairline across a tube's shine/shade at a chunk joint; a seam notching the outline or stopping short of its edge; a short mark touching nothing; hose texture with hard straight sides, restarting or cut at a joint; a rod outline breaking as it moves; text crossing its window; shader spilling past a rim. Compare with the previous round's shot.
5. **Shaders:** the same regions during the effect, plus contact sheets slowed with `["slow", 0.05]` (`webgl.md`, section 9).

**Detail pass.** Last, sweep at 4× in a grid of crops (subject and mechanism for a Figure, whole drawing for a Hero or Epic; `SKILL.md`, workflow step 1) for any face, corner or stretch of base with nothing true on it. Add the real parts that belong there (screws, seams, bevels, label plates, scales, brackets; `SKILL.md`, "Every creation is highly detailed"), never decoration belonging to no part.

## Light-theme shaders
Light is the shipping theme, and on paper a glow is ink. Light conversions fail review first on what one frame doesn't show: ink rising while light falls, a pale flash, a salmon stage, a fringe beside a stroke. Measure the ink as well as looking (`webgl.md`, section 8); the hook, region choice and worked examples are in `verify-light-shaders.md`.

- **Ink per frame** follows the physical quantity monotonically, per region that matters (a cavity, the core, an area only the fallback covers), run slowed across first light, every phase change and the fade-out: up as the light comes in, down as it goes, no hump at a hand-off, no dip at first light.
- **Colour along the ramp** for anything that heats or cools: dull red → orange → yellow → near-white, rim cooler than centre, no salmon or grey stage.
- **Cross-sections** of a flame, jet or stream peak on the axis and fall to translucent edges; an edge-heavy profile is a hollow, outlined flame.
- **Strokes at 8–16×** wherever ink meets an SVG stroke: no pale gap, no ink over the line, no stroke the ink cleared.
- **Both paths, and nested:** the dark build matches its baseline (every light change is gated on `uLight`); a dark plate on a light page and a light plate on its own each work with and without WebGL.

## The review checklist
**It is an object**
- [ ] At a glance, one real, well-made thing you can name.
- [ ] Mechanism maps to concept: what moves, and what it means, in one sentence.
- [ ] Not a stack of abstract plates, not one plain slab.

**Parts and volume**
- [ ] 30–60 solids inline; a hero with genuinely more parts can far exceed it (Raptor ≈270). Every part rests on another, with a job.
- [ ] Sides shaded, tops lighter; bevels on main slabs; halo under base and lifted parts.
- [ ] Small details belong to parts: plate-corner screws, grooves, rulers, knurls, label plates.

**Lines**
- [ ] At 4×, every line ends on a face, another line or a terminal dot. Nothing stops in the air.
- [ ] No leader lines, balloons, dimension arrows or floating labels; at most one engraved label.
- [ ] Painter's order is right everywhere: nothing behind shows through, springs and frames are split.
- [ ] **Audit zero.** With pipes, cables or round parts, `node build.mjs --audit` ends `audit passed`, assembled, apart and in every replayed explode frame (opening, closing, reversing). No interlock hidden with a key bias; every excused pair (`allow`, `crowd`) looked at at 8×.
- [ ] No pipe or cable passes through another pipe, cable or solid; every crossing drawn in depth order, nearer line on top, crossing on straights, well apart in depth.
- [ ] No line runs across the subject's face where it could run beside the structure; no bend pinches to a V; no bend, end or clamp lands on another line's outline, assembled or apart.
- [ ] Every flange sits on its port (saddle pad if curved); every collar, clamp, band, bellows and valve gaps the pipe it wraps; valves and bellows on straights; no route doubles back on screen; every end, apart too, ends on a flange, coupling, connector or terminal dot.
- [ ] **Junction close-ups.** Every junction area shot at 4× in both themes, assembled and apart (see "Close-ups"), and each PNG read.
- [ ] **No staircase.** Curved surfaces smooth-shaded at 4×: no stepped tone blocks, scalloped terraces, pale wedge, straight-cut band end or band-joint kink; waisted bodies follow their true outline; seams meet the outline without a nick.
- [ ] **Line ends zero.** `node scripts/lines.mjs` prints `line ends: 0` on both themes and in every resting pose; every `free` end is a rule line standing for text, a needle tail or a pointer tip.
- [ ] **Shapes are true.** No stand-in shapes: what is recorded is what is drawn, including rods that slide.
- [ ] **No abrupt texture ends.** Rows of ribs, bolt dots, rule lines or grooves end on a real edge or fade out, never stop at full strength mid-surface, flat faces included. Box seams wrap corners, rib rows end on seams, ticks sit on a ruler strip, hose texture follows its cross-section through every chunk joint. Pipe stripes run onto end caps, no hairline at chunk joints, even on a volute.

**Tone and colour**
- [ ] Base `lo`, structure `mid`, subject `hi`, exactly one `lit` accent.
- [ ] Monochrome, unless colour is the subject.

**Card and words**
- [ ] `Fig n` / title / hint / live readout are in the corners, with legend keys, caption under the card.
- [ ] Every number true, from the model; readout words and numbers from the same instant (a phase word beside a lagging gauge reads `relief 85 bar` before the valve cracks).
- [ ] Text the machine displays fits its window at its widest string and is clipped to it.

**Motion and access**
- [ ] Eased, calm, no snapping; idle tour; pauses on interaction.
- [ ] Stops offscreen; still under `--reduced`; no console errors (including React key warnings).
- [ ] Keyboard works, the focus ring shows, and `aria-valuetext` reads the state in words.

**Shaders (if the figure has one; `references/webgl.md`)**
- [ ] Contact sheet across every transition (start, phase changes, steady, stop), slowed `["slow", 0.05]` (or `--preload` `window.__driveSpeed=0.04` if it starts on load): no sudden colour switch, one-frame flash or cut-out; brightness never rises during fade-out.
- [ ] 2× and 4× crops where the effect meets the SVG: no seams, hard edges, banding, dark collars or double lines; things on a plane register with that plane's lines.
- [ ] The canvas's outer rows and columns read alpha 0 in every phase.
- [ ] Without WebGL (`--no-webgl`) the SVG alone still reads; under reduced motion you get one still, representative frame; the loop stops when idle and offscreen.
- [ ] **Light theme** (`webgl.md`, section 8; above): glows read through saturation (saturated body, pale core, coloured rim), never dark or brown ink; lit surfaces tinted, the cavity a darker physical ground; hot bodies in blackbody order, no salmon stage; smoke and steam light grey; no halos in empty air.
  - Ink per frame follows the light monotonically through first light, hand-offs and fade-out; ink stops at each stroke's inner edge at 8–16×; the fallback shows the same inks and ground and hands over without a dip; dark unchanged, dark plate on a light page works.

**Composition**
- [ ] Centred, filling 55–65% of the card, clear of corner labels.
- [ ] Readable at 390 px, no sideways scroll, part selected and during a burn, not only at rest; longest readout clear of the controls.

## Common faults
`verify-faults.md` maps what you see to the fix: painter's order, rings, flat sides, sparseness, shader jumps and glow edges, light ink, pipes and collars, stepped tone, texture ends, seams, hoses, rods, window text.

## Detail Files
- `references/verify-drive.md` — the full `drive.mjs` action table and traps (slow mode and timers, drag and `setPointerCapture`, phase waits, module scope). Open with `muse.read` before writing an action list that slows time, drags, or films a transition.
- `references/verify-audit.md` — sample audit output, the meaning and fix for every audit line, and the full 3D orbit command set. Open with `muse.read` when an audit or turn-audit line fails.
- `references/verify-light-shaders.md` — the ink-per-frame hook (`ink.js`), choosing the region to measure, and worked examples. Open with `muse.read` when checking a shader's light build.
- `references/verify-faults.md` — the common-faults table: what you see, and the fix. Open with `muse.read` when a close-up shows a fault you can't name the fix for.
