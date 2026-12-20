# Kit API

Everything is in `kit/iso-kit.ts` (same API in `kit/iso-kit.mjs`). World `[x, y, z]`: x/y on the floor, z up, units ~1 px. Screen `[sx, sy]` in the SVG viewBox. Paths are SVG `d` strings, rounded to 0.1.

§§7–13 and 15 keep summary and governing rules here; full reference is in the detail files at the end.

## Contents
1 Types · 2 Camera · 3 Solids · 4 Lines on faces · 5 Parts library · 6 Moving things · 7 SVG strings · 8 Card and page · 9 React · 10 Round parts (`kit/lathe.mjs`) · 11 Pipes/tubes/cables (`kit/tube.mjs`) · 12 Audit (`kit/audit.mjs`) · 13 WebGL (`kit/gl.mjs`) · 14 Tools · 15 Turning groups

## 1. Types
```ts
type Flat = [number, number];  // screen point
type Point3 = [number, number, number];  // world point
type Plane = [number, number];  // floor point (x, y)
interface Plan { x: number; y: number; w: number; d: number; r: number }   // rounded rectangle on the floor
interface Projection { origin: Flat; scale: number; azimuth?: number; elevation?: number }
interface SolidPaths { fill; outline; crease; top; shades: string[4]; bevel?; seamless? }
type Tone = "hi" | "mid" | "lo" | "faint";
type LineTone = Tone | "lit" | "red" | "green" | "blue";
```

## 2. Camera
`fitProjection(points: Point3[], width, height, { pad = 24, headroom = 0, azimuth = 45, elevation = 30 })` centres and fits the points in the viewBox — pass every extreme, e.g. `boxCorners(plan, z0, z1)` and the tallest tip. `iso(point, P)` world→screen; `depthOf(point, P)` larger = nearer (sort ascending, back to front); `towardViewer(P)` the floor direction at the viewer, `[cos a, sin a]` (faces whose normal points this way are visible); `screenRise(h, P)` screen px a height `h` covers; `cameraOf(P)` the raw sines and cosines.

## 3. Solids
All solids are prisms: a floor outline extruded straight up.

- `slabOf(plan, z, h, P, steps = 8, bevel = 0)` — rounded box. `steps` = points per corner (2–4 small parts, 8–10 large rounded). `bevel` (0.3–1.6) adds a highlight line inset on the top along the visible edges, into the silhouette corners.
- `cylinder(cx, cy, r, z, h, P, steps = 32, bevel = 0)` — round post, puck, foot, knob, pad (16–20 steps small, 56–72 big discs).
- `extrude(ring: Plane[], z, h, P, { convex = true, bevel })` — any floor outline; concave outlines need `convex: false` (fill becomes faces, not a hull).
- `ringOf(plan, steps)` / `roundedPlan(plan, steps)` — rounded-rectangle outline points (the same). `circleRing(cx, cy, r, steps)` — circle outline points.
- `insetPlan(plan, by)` — shrink a plan (negative `by` grows it), radius kept sensible. `corners(plan, inset)` — four inset floor points, for feet and screws. `boxCorners(plan, z0, z1)` — eight corners, for `fitProjection`. `haloOf(plan, z, h, P)` — soft-shadow fill path (`<path class="iso-halo">`).

A `SolidPaths` holds `fill` (paper-coloured, hides what's behind), `shades[0..3]` (visible sides by light), `top` (lighter), `crease` (top meets sides), optional `bevel`, `outline` (silhouette); `solidSvg`/`<Solid>` paint in that order.

## 4. Lines on faces
`onTop(points: Plane[], z, P, closed?)` polyline and `lineOnTop(a, b, z, P)` segment on a horizontal face; `planOutline(plan, z, P, steps)` rounded-rectangle outline for grooves/inlays (with `insetPlan`); `ring(cx, cy, r, z, P, steps)` circle on a face (screw rings, bezels, seats); `segment(a, b, P)` any 3D segment; `rise(at, z0, z1, P)` vertical segment; `pointsAt(points, P)` projected points for screw/rivet dots; `dotGrid(x, y, cols, rows, gap, z, P)` perforations; `topMatrix(at, z, P, along = "x")` / `sideMatrix(at, z, P, "left" | "right")` transforms laying text flat on a top/vertical face for `faceTextSvg`/`FaceText`.

## 5. Parts library
- `knurl(cx, cy, r, z0, z1, count, P, inset = 0.4)` — vertical lines on a cylinder's visible half. `sideArc(cx, cy, r, z, P, steps)` — visible front half of a horizontal circle on a cylinder side (seams, bands).
- `sideSeam(plan, z, P, steps = 8)` — the same for a box: visible near half of the rounded plan at height `z`, wrapping corners, ending exactly on the slab's vertical silhouette edges. Pass the slab's own `steps`; draw as the slab's `inner`. This is how to draw a weld bead, band, lid seam or trim line on a box — never a `segment` inset from the corners. `ringSeam(ring, z, P)` is `sideSeam` for any floor outline.
- `sideRing(center: Point3, r, "x" | "y", P)` — circle on a vertical face (bores, rod ends, lenses). `coil(from, to, [cy, cz], r, turns, "x" | "y", P)` — `{ back, front }` spring halves; paint back → rod → front.
- `topTicks(from, to, step, every, edge, z, [minor, major], P, axis)` — `{ minor, major }` ruler ticks on a top face, growing from `edge` in +y (or +x); `sideTicks(from, to, step, every, face, top, [minor, major], P, axis)` hangs them down a vertical face; `radialTicks(cx, cy, r, count, every, z, [minor, major], P, from = 0, span = 2π)` dial/turntable ticks, angle 0 to −y, clockwise from above.

## 6. Moving things
`translateAlong(P, [dx, dy, dz])` returns a `"translate(x y)"` moving a pre-built group by a world offset (carriages, drawers, plungers, lifts). `holdStill(element, [dx, dy])` gives every `[data-hold]` element inside the opposite translate, so a clip stays put while its group moves `[dx, dy]` screen units — call with the same offset whenever you move an item holding a `G.rodOut` clip. `axisVector(P, [1, 0, 0])` is one world unit's screen vector, for turning pointer movement into world movement. Rotations about z can't be a screen transform: rebuild the paths each frame/step (cheap for a needle, pointer, small part).

## 7. SVG strings (framework-free)
Full reference: `references/kit-svg.md`. Traps that matter every build:

- `solidSvg(paths, { tone = "hi", crease = "faint", halo, lit, flat, className, inner })` — `inner` is line markup just before the outline, for seams/bands under the silhouette stroke (React `Solid` prop too). `paths.seamless` (smooth lathe, `sphereOf`) gets `data-seamless`; `ISO_CSS` strokes each tone region in its own colour, 0.4 wide, so no hairline seams.
- `lineSvg(d, { tone = "lo", dotted, dashed, flow, className, free })` — `flow` animates dashes for things moving along a path. `free: true` (or `"start"`, `"end"`) writes `data-free`, telling `scripts/lines.mjs` an end is meant to stop on a bare face (printed-text rule lines, a needle's tail, a pointer's tip). Every other line end must land on something.
- `dotsSvg(points, { size = 0.5, tone = "mid", pulse })` — a point may carry opacity as a third value (`[x, y, 0.4]`), how `dotsOf(..., { fade })` fades a bolt circle out instead of stopping it.
- `fadedSvg(list, style)` draws opacity-carrying lines (`ribsOf(..., { fade })`), grouped in 0.05 steps, under 0.02 dropped. `fadeLineSvg(points, { fade, tone, stops })` fades one line's ends out instead of stopping (ramps carry `data-free`; keep a ramp under a quarter turn — its gradient follows the chord).
- `wireSvg(from, to, { via, tone, dotted, dashed, flow, ends, size })` connector with terminal dots; `faceTextSvg(transform, text, { size, tone, anchor })`; `groupSvg(children, { class, transform, "data-part" })`; `figureSvg({ width, height, label, body, standalone, className })` — `label` says what the object is and shows, `className` stacks it under a canvas (`rt-back`, `rp-back`).

## 8. Card and page
`plateHtml({ fig, title, hint, readout, keys: [{ mark, label }], caption, body })` is the card (`mark`: `raised`/`flat`/`lit`/`edge`/`dim`/`dotted`/`dashed`/`red`/`green`/`blue`; readout carries `data-readout`). `pageHtml({ title, theme = "dark", body, script, width = 650 })` is standalone with `ISO_CSS` inlined (`kit/iso.css` is the same text). From `scripts/inline-kit.mjs`: `kitScript()` prepends the kit for live code; `glScript()` inlines `kit/gl.mjs` after it (`kitScript() + glScript() + live`), or alone if live code calls no kit function (Raptor: `glScript() + LIVE`) — never redeclare `smooth`/`burst`/`settle`, a second `const smooth` kills the page. `turnScript()` inlines the 3D runtime (internals `t3`/`T3_`): `turnScript() + glScript() + live`.

## 9. React components
`kit/react/draw.tsx` (server-safe): `<Solid … inner />`, `<Line … free />`, `<Wire … />`, `<Dots … />` (opacity `[x, y, alpha]`), `<FaceText …>`, `<IsoFigure …>`, `<Plate …>`. `kit/react/live.tsx` (`"use client"`): `useReadout()` (`{ anchor, say }`), `useLoop(tick, running)` → `kick()`, `follow`, `spring` (true when settled), `useEased`, `useInView`, `useStillness`, `asksForStillness`, `Stage` (`data-inview`). Props/signatures: `references/kit-svg.md`.

## 10. Round parts on any axis (`kit/lathe.mjs`)
`kit/iso-kit.mjs` builds prisms that stand on the floor; `kit/lathe.mjs` turns a profile around **any** axis (bells, chambers, flanges, valve bodies, volutes, fittings, angled actuators, connectors on a vertical face) and returns the same `SolidPaths` as `slabOf`. Import `import * as G from "../../kit/lathe.mjs"`. Full reference: `references/kit-lathe.md`.

A frame is `{ o, a, u, v }` (origin, unit axis, two unit radial directions); a point is `(s, r, angle)`. `frameAlong(o, a)` chooses `u`/`v`; `frameOf(o, a, u, v)` makes angles mean something. Also `pointOf`, `radialOf`, `tangentOf`, `angleToward`. A meridian is `[s, r]` points; `[s, r, 1]` marks a smooth ring (no crease — bells, domes). `solidOf(profile, F, P, options)` is the usual turned part; the general form is `lathe(meridian, F, P, { steps, fill, hole, bevel, rims, smooth, waist })`. Also `disc`, `ringBand`, `prismOf`/`stadium`, `saddleOf` (seat a flange on a curved body, no rim gap), `sphereOf` (a `seamless` ball, far cheaper than a smoothed profile), `outlineOf`, `softOf`, `stepsFor`, `silhouetteOf`/`silhouettePoints`, `profileCurve`.

**Smooth shading.** Without it a curved profile staircases into tone blocks; any smooth vertex shades smoothly on its own (`smooth: "auto"`; `false` opts out, `true`/`{ rows }` forces, `{ slope }`/`{ slope, radius }` analytic). **Hand-typed knots are not a curve** — interpolated `dr/ds` plateaus at knots and overshoots between them, so tone bands stall and lurch; any curved body larger than a fitting gets an analytic profile and `smooth: { slope }` (audit `wobble` flags the rest). Mark every curved knot smooth, or four-tone quantisation follows each facet row. Smooth is heavier (small ball ~9 KB vs `sphereOf` under 3 KB): `sphereOf` for balls, low `rows` on small parts.

**Long bodies in bands:** `bandsOf(profile, cuts, F, P, { slope, radius, … })` cuts one body into depth-sortable bands sharing `steps`, normal field and surface; `sidesOf` draws one continuous outline. Never hand-build bands from separate `bandOfProfile` chords — tones step and outlines kink at every joint.

**Lines/dots on round surfaces** draw only what faces the viewer (`slope` = `dr/ds`): `arcOf` (seams/welds — draw *under* the outline via `inner`, or a seam cap notches the silhouette), `circleOf`, `ribsOf` (`fade` + `fadedSvg`, `seams`), `rodOut` (rod from a gland: clip, `holdStill`, `A.slide`), `spokesOf`, `dotsOf` (`fade`, not a high `least`), `fadeOf`, `facingOf`. **3D paths:** `fillet` (with `P`/`tube` an edge-on bend grows so the outline doesn't fold, but legs cap it), `resample`, `pathLength`, `cut`, `pointAlong`, `tangentAlong`, `spiral`, `arcPoints`. **Camera/vectors:** `viewOf` (`dot3(p, viewOf(P))` = `depthOf`), `lightOf`, `scaleOf`, `toneOf`, `bandOf`, `hullOf`, `runsOf`, `dot3`/`add3`/`sub3`/`mul3`/`len3`/`unit3`/`cross3`/`lerp3`.

## 11. Pipes, tubes and cables (`kit/tube.mjs`)
```js
import { tubePieces, tubeSvg, runsOf, crossingsOf } from "../../kit/tube.mjs";
```
Full reference: `references/kit-tube.md`.

`tubePieces(points3, radius, P, { maxLength = 30, spacing = 2.2, closed, breaks, gaps, caps, stripes, rings })` splits a route into ribbon chunks (paper body, shine, shade, edge lines), no seam/notch at joints. `radius`: number or function of `t`; `breaks` force chunk ends; `gaps` are collar/clamp/valve-covered spans, elliptically capped to meet flange faces; `rings` adds braid/corrugation/armour, continuous through joints, fading to the limbs. Pieces carry `mid` (depth key), `wide` (stripes, once per route), `points`/`radii` (record for audit), `ends`. `tubeSvg(piece, { tone })` draws one; `runsOf(total, gaps)` drawn spans; `crossingsOf` clamp crossings to gap. `.tb-*` fills are in `ISO_CSS`; override only to restyle.

Draw each piece at its own depth (`G.dot3(piece.mid, G.viewOf(P))`); short pieces (`maxLength` 6–18) where a pipe weaves, long (400) for a floor ring; dense figures: let `orderKeys` (§12) settle keys, don't tune by eye. **Anything that wraps a pipe splits it:** gap the pipe at every collar/band/clamp/valve (`gaps: [[at - t/2, at + t/2]]`), or no key can order chunk against collar. The Raptor `pipe()`/`cable()` pattern is in the detail file.

## 12. The audit (`kit/audit.mjs`)
```js
import * as A from "../../kit/audit.mjs";
```
Full reference: `references/kit-audit.md`.

**The hook:** one recorder, helpers put items and record shapes into it, settle keys, end with `auditOrExit`:
```js
const R = A.recorder(P, { order: STAGGER, spring: SPRING });
R.put({ piece: "base", at: centre, bias: 0.1, svg, shapes: [R.solid(A.slab(plan, 0, 6, { name: "base.plate" }))] });
R.route("base.cable", route, 0.6, { piece: "base", gaps, limp: true });
A.settle(R, P);
R.items.sort((a, b) => a.key - b.key);
A.auditOrExit(R, P, { crowd: [] });
```
`node build.mjs --audit` prints the report and exits non-zero on any failure; without the flag `auditOrExit` returns at once. No `order` (nothing comes apart) reduces every explode check to the rest pose. Run `settle` on every build.

Record a shape for everything drawn, in world units, as you build — `coverage` catches stand-ins that leave checks blind. Constructors: `solid`, `lathe`, `body`, `disc`, `ring`, `box`, `orientedBox`, `slab`, `extruded`, `cylinder`, `prism`, `traced`, `ball` (`meta.flats`), `tube`, `slide`; helpers `moved`/`sdf`/`boundsOf`. `meta`: `name`, `owner` (a pipe's own fittings, not collisions), `touch`, `bundle`, `joined`, `limp`, `anchor: false`, `fitting`, `seated`, `cut`, `curve`; tube runs add `tips`/`tipAxes`/`tipRims`/`free`/`offset`/`total`. Shapes carry `move`/`ride`/`piece` for posing in any explode state.

`audit(R, P, { allow, crowd, cover, … })` measures what the eye misses: clearance rest/apart/every frame, crowding (bends/ends/clamps on another line's outline, slender solids as lines), `coverage`, terminals, loose ends, folds, self-overlaps, `wobble`, `seats`, `supports`, depth order (`overlapsOf` ray-casts, `orderKeys` settles, `depthOrder` checks). It never sees line markup — `scripts/lines.mjs` for that. Explode states replay the live page's springs/stagger (`springStates`, `reversalsOf`, `prefixStates`, `uniformStates`), so audit and page can't drift.

## 13. The WebGL layer (`kit/gl.mjs`)
Full reference: `references/kit-gl.md`; craft rules and a minimal page: `references/webgl.md`.

- `GLSL_ISO` is the prelude `glLayer` prepends: uniforms `uCanvas`, `uView`, `uOrigin`, `uK`, `uCam`, `uTime` and functions `viewOf`, `project`, `towardViewer`, `rayOf`, `pixelOf`, `lightDir`, `onFloor`, `onWallX`, `onWallY`, `hash12`, `hash13`, `noise2`, `noise3`, `fbm2`, `fbm3`, `window`, `tonemap`. Don't redefine any in your fragment — GLSL rejects a second `rayOf`.
- `rayOf(vb)` is the world point under viewBox point `vb` on the camera-facing vertical plane through the origin; `rayOf(vb) + t·towardViewer()` is the pixel's ray, larger `t` nearer. `pixelOf()` is world units per canvas pixel.
- `glCamera(P)` → `{ origin, k, cam }`; works in Node, put it in the page `DATA`.
- `glLayer({ canvas, fragment, view, camera, uniforms = [], fixed = {}, extensions = [], maxRatio = 1.5, onError })` → `{ gl, extensions, set, draw, clear }`, or `null` without WebGL/on compile error. `uniforms` are per-frame, `fixed` set once; values are numbers/arrays (`vec2`–`vec4`, longer = uniform array); no ints, matrices or samplers through these calls.
- `GLSL_TURN` is opt-in 3D-figure GLSL (group poses, cover masks) and defines `toWorld` — don't prepend it to a fragment declaring its own. `glslPose(Name, prefix)` is the same for any group.
- `smooth`, `burst`, `settle` are plain JS: import from `kit/gl.mjs`, or free via `glScript()`.

## 14. Tools
- `scripts/capture.mjs` — one-shot screenshots (desktop, phone, hover, keys, timed, 4× zooms, reduced motion, console), WebGL on (SwiftShader); `--times` from the first shot, `--key` sends `drive.mjs` codes (`7` = `Digit7`, `Comma` sends `,`).
- `scripts/drive.mjs` — scripted headless-Chrome sessions, WebGL on (scroll, move, click, key, slow, until, eval, shots, contact sheets); `--no-webgl` checks the SVG fallback, `--preload file.js` runs before the page's script. For shader transitions/sequences; see `references/verify.md`. Its `["lines"]` action is the line-end check, `["turn", value, group?]` sets a turn group via `window.__isoTurn`, `["orbit", out.png, from, to, step, …]` makes an angle-labelled contact sheet (15° full turn; 0.1° across an order change; 1° across a fold-prone bend).
- `scripts/lines.mjs` — line-end check: every texture line ends on a stroke, dot or outline, or under a later fill; `--out` rings failures, exits 1 on any. See `references/verify.md`, "Line ends".
- `scripts/inline-kit.mjs` — `kitScript()`/`glScript()`/`turnScript()` as plain script for standalone pages.
- `scripts/turn-check.mjs` — 3D figures: `build.mjs --fidelity`, `page.html --order` (needs `--verify` build), `--pops`, `--lines`, `--perf`, `--states`, `--part`, `--out`; every check runs its planted control first (`references/3d.md` §14). `scripts/turn-bench.mjs` — `emit`/`order` CPU time over 360 angles, per part kind (median of 7).

## 15. Turning groups (`kit/turn.mjs`, `turn-build.mjs`, `turn-audit.mjs`)
The optional 3D mode. Guide: `references/3d.md`; full reference: `references/kit-turn.md`.
```js
import { turning, separate, gjk } from "../../kit/turn-build.mjs";
import { TURN, TURN_CSS } from "../../kit/turn.mjs";
import * as TA from "../../kit/turn-audit.mjs";
```
`turning(P, { recorder, scale = 1 })` gives `T`: `T.group(name, { parent?, turn | slide | hinge | free })`, `T.layer`/`T.stack`, constructors `T.prism`, `T.round`, `T.lathe`, `T.ball`, `T.tube`, `T.fixed`, `T.plane`, `T.billboard`, `T.split` (rest world coordinates; signatures in `3d.md` §4), `T.build({ statics, poses, verify, strict })`. `details`: seams, ribs, bolts, dots, rings, rules, bevel (each constructor its own subset). Materials: `gold`, `chrome`, `steel`, `gunmetal`, `rubber`, `brass`, `copper`.

`TURN.mount(stage, data, { onHold, onFrame, follow })` is the controller (`set`, `render`, `angleAt`, `values`, `pose`, `detach`, `anchor`, `cover`, `order`, `events`, `stats`, `destroy`, …) installing `window.__isoTurn`; beside it `TURN.cover`, `poseUniforms`, `anchor`/`floorOf`, `rotation`/`quat`/`compose`, material/CSS helpers. Orbit audit: `TA.orbitOrExit(T, R, P, …)` ends `turn audit passed` only for a full run (`partial` with `only`, `quick` with `quick`).

## Detail Files
Open each with `muse.read` when its work comes up.
- `references/kit-svg.md` — §§7–9: SVG-string options, card/page, inline scripts, React components.
- `references/kit-lathe.md` — §10: frames, smooth shading, lathe/bands/saddle/sphere/silhouette, round-surface lines/dots, 3D paths, Raptor-bell example.
- `references/kit-tube.md` — §11: `tubePieces` joints/caps/stripes/`rings`, depth-sorting, gapping at collars, Raptor `pipe()`/`cable()`.
- `references/kit-audit.md` — §12: recorder, shapes/`meta`, explode states, every check, thresholds, excuses.
- `references/kit-gl.md` — §13: `GLSL_ISO`/`GLSL_TURN`/`glslPose`, `glLayer` uniform types, `smooth`/`burst`/`settle`.
- `references/kit-turn.md` — §15: `turning`/`T` members, `details` subsets, `TURN` controller/pipeline, orbit-audit exports.
