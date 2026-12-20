# WebGL inside the drawing

How to put a shader effect (fire, water, light, glow) inside an isometric figure so it reads as part of the same object, through the same camera. Shipped examples: `examples/raptor-engine/` (plume, shock, splash, steam) and `examples/ripple-tank/` (caustics, shadows, rippled water); read their `live.js` next to this page.

The user loved the first shader figure but noticed its colour changed instantly between phases, as if the effect had been cut. So the bar is: **nothing pops, nothing is cut, and everything sits in the drawing's perspective.** Worked stacks, the bug behind each craft rule, light recipes and verification procedure are in the detail files at the end.

## 1. When a shader earns its place

Use one for things lines can't draw: emitted light and glow, fire and exhaust, water surfaces, caustics, soft shadows from a real lamp, smoke and steam — continuous fields that are the subject or what it does. Not for solids (parts, edges, ticks, screws stay SVG), decoration (shimmer, gradients, bloom, noise; if deleting it leaves the explanation intact, delete it), or what SVG shows well (a glowing LED is a `lit` dot).

The SVG must read alone: the Raptor without WebGL still shows engine, rim light and CSS deck glow; the ripple tank draws crests/nodal lines as SVG (`patternOf`), clipped to the tank shadow's outline, hidden with `.rt-stage[data-gl] .rt-fallback { display: none }` once WebGL runs.

## 2. The layer stack

A shader can't be depth-tested against SVG, so order layers: back SVG (what the effect covers, `k.figureSvg` with role/label), canvas (the effect, absolute inset 0, `pointer-events:none`), front SVG (what covers the effect, `aria-hidden`) — one `position: relative` stage, same viewBox throughout.

For each part ask: **covered by the effect, or covering it?** If both: split the art into pieces sent to the right layer/slot; model it in the shader as an occluder (box/cylinder/torus — Raptor columns are opaque boxes, air integrals start at `max(tGround, tColumn)`; its deluge ring is a torus in `groundHit`, lit inside only); or split the effect across a second canvas above the front SVG, an analytic proxy sending each sample back (weight `1 − f`) or front (`f`), each drawn once, proxy generous.

```css
.fx-stage { position: relative; touch-action: pan-y; }
.fx-stage > svg, .fx-stage > canvas { display: block; width: 100%; height: auto; }
.fx-stage > .fx-layer { position: absolute; inset: 0; height: 100% !important; pointer-events: none; }
.iso:not([data-theme="light"]) .fx-gl { mix-blend-mode: screen; }
```

Screen only brightens: a canvas that must also darken (ripple water tinting paper through it) stays normal-blended in dark too. Front SVG taking hover gets `pointer-events: none`, its items `visiblePainted`. Full Raptor/ripple stacks: `webgl-examples.md`.

## 3. The camera contract

`kit/gl.mjs` prepends `GLSL_ISO` to your fragment so the shader sees `iso()`'s camera: `uCanvas` (device px), `uView` (viewBox `[W,H]`), `uOrigin`/`uK` (origin; screen units per world unit, = `scaleOf(P)`), `uCam` `(sinA, cosA, sinE, cosE)`, `uTime`; `viewOf(gl_FragCoord.xy)` device px → viewBox (flips y); `project(p)` world → viewBox, identical to `iso()`; `towardViewer()` unit 3D view direction `(cosA·cosE, sinA·cosE, sinE)` (not the JS 2D floor direction of the same name); `rayOf(vb)` the pixel ray's point on the vertical plane through the origin facing the camera; `pixelOf()` world units per canvas pixel across screen, `(uView.x / uCanvas.x) / uK`; `lightDir()` = `lightOf(P)`; `onFloor(vb,z)`/`onWallX(vb,x)`/`onWallY(vb,y)` the world point on that plane under the pixel, round-tripping exactly with `iso()` (`project(onFloor(vb, z)) == vb`); `hash12/13`, `noise2/3`, `fbm2/3`; `window(x,a,b,soft)` 1 inside `[a+soft, b−soft]`, 0 outside `[a−soft, b+soft]`, 0.5 at `a` and `b`; `tonemap(c,exposure)` = `1 − exp(−c·exposure)`, instead of `clamp`.

Build from world points and sizes; screen size is world × `uK`. Screen-space effects float, pierce the deck, or ignore camera changes. Antialias in world units: `pixelOf()`, divided by sinE (`uCam.z`) for floor depth, cosE (`uCam.w`) up a wall; soften registered edges ~`0.7 * px`. Where refraction stretches the image, widen penumbra by the shifted/unshifted footprint ratio via `GL_OES_standard_derivatives` (`fwidth`, exactly 1 at rest) with an `#ifdef` fallback.

## 4. Ray-marching in the iso camera

Orthographic, uniform scale, orthonormal projection rows. Every pixel is a ray `p(t) = p0 + t·V`, `V = towardViewer()`, `p0` any world point under it (`onFloor`/`rayOf`); larger `t` is nearer. Screen distance / `uK` is the exact perpendicular distance from ray to a world point, so spherical flashes/shocks/glows from that distance are world-correct; closest approach `tc = dot(C − p0, V)`. A Gaussian (`tc`, `sigma`) behind an occluder at `tLow` is visible by `1/(1 + exp(2.41·(tLow − tc)/sigma))` — soft but geometric.

Marching a volume: find the first opaque hit (floor plus SVG heightfields, from the same profile numbers) and treat only `t > tLow` as air; bound the march simply (Raptor: radius-132 cylinder, ground hit to exit plane) and window every term to zero before the bound; dither samples (`t = ta + (i + hash12(gl_FragCoord.xy))·dt`); normalise each term by its chord (`r² = u² + (t·cosE)²`; vertical-axis Gaussian radius `σ` integrates to `σ√π/cosE`; weight `dt·cosE/(σ·1.772)`). A uniform cylinder projects sqrt-shaped and loses its edge: dark gets a limb shell (Raptor orange shear layer at `0.9·Re`), light weights the body toward the axis instead (8.4). Thin discs stay analytic (exact ellipse along the ray; Mach disks `u² + ((s0 − sc)/tanE)² < rm²`); thin spherical shells are limb-brightened ∝ `rs·w/sqrt(rs² − d² + 2·rs·w)` — square the profile or it reads as a milky bubble.

## 5. Registering shader content to the SVG

- **Same numbers:** SVG plans/heights via `DATA` into `fixed` uniforms (ripple tank: `inside`, `outside`, `paper`, `base`, `round`, `z`, shadow-casters' plans; its `FIXED`); same rounded rectangles via signed-distance `sdRect`, so lit corners end on drawn radii.
- **Same plane:** `onFloor`/`onWallX`/`onWallY` for the content's plane (ripple: paper `onFloor(vb,uZ.x)`, water `onFloor(vb,uZ.z)`, near glass `onWallX(vb,uNear.x)`/`onWallY(vb,uNear.y)`), never screen offsets.
- **Through an opening, masked twice:** content behind a sight glass/window/recess/gauge is masked by its own plane × the opening in its plane; one mask spills ~0.4 px past the rim and leaves bare face inside. Recess inner walls go in the front SVG, shaded by facing (`craft.md` §10), so the offset reads as wall.
- **Only the deviation moves:** displacement effects (refraction) apply only the difference from rest — ripple tank: bent sight line minus flat-water line — fading to zero near anything drawn over them (`legClear` round legs).
- **Heightfields match the lathe** (`ground(r)` = deck disc + flame-cone profile, same numbers as `G.solidOf` in `build.mjs`), so hard edges fall only at real silhouettes. Check at 4× (§9).

## 6. API and a minimal page

```js
import { GLSL_ISO, glCamera, glLayer, smooth, burst, settle } from "../../kit/gl.mjs";
import { kitScript, glScript } from "../../scripts/inline-kit.mjs";
```

`glCamera(P)` → `{origin, k, cam}` for page `DATA`. `glLayer({canvas, fragment, view, camera, uniforms, fixed, extensions, maxRatio = 1.5, onError})` compiles `GLSL_ISO + fragment` premultiplied-alpha WebGL1; `fixed` sets geometry/theme uniforms once, `extensions` are prepended where available. Returns `{gl, extensions, set, draw(values, time), clear}` or `null` (no WebGL / compile fail; `onError` gets the log). `draw` resizes to CSS box × `min(maxRatio, devicePixelRatio)`, sets camera/`uTime`, draws one triangle; `clear` only if drawn. `smooth`/`burst`/`settle` are the envelopes uniforms ride on (§7, `motion.md`); `settle` returns true while moving. `glScript()` inlines `kit/gl.mjs` after `kitScript()`; live code must not redeclare its names.

Uniform values: number, 2–4 array (`vec2`–`vec4`), or longer array/`Float32Array` via `uniform1fv` to `float name[N]`. No ints/matrices/samplers through these calls — more data goes in a texture on `layer.gl`, one per layer. Unknown/optimised-away names are skipped. Fragment writes **premultiplied** `gl_FragColor`; canvas must match the SVGs' box and aspect (`viewOf` assumes uniform scale). Complete minimal page: `webgl-examples.md`.

## 7. Craft rules

Cases behind each rule: `webgl-craft.md`.

**Nothing pops.** Every uniform rides a smooth envelope; never 0→1 in a frame. One-shots use `burst(age, rise, fall)`, 50–90 ms attack, whole-card flashes low. Phase changes crossfade by the physical quantity on a spring, not by terms switching. Colour has its own slow `settle` envelope; brightness is a separate level falling monotonically as hue rises; springs critically damped, neighbours rechecked when one changes. Fade-out brightness only falls — freeze glow at shutdown, scale only by falling quantities. One-shot flags belong to the event. Changes travel through the medium: record source history, each point reads its age (`r/groupSpeed`), phase kept continuous, no amplitude damping while it moves. First light fades in; in light it only brightens (8.2).

**No hard cut-offs.** Every term reaches zero before any `if`, bound, plane or canvas edge (`if` only where provably ~0); last canvas rows/columns read exactly 0. Cell noise: `offset + wobble + radius + tail` under half a cell, or test 3×3 neighbours. `atan` radial noise seams — use `noise3` of the direction. CSS gradients: `circle closest-side`.

**World space.** Shocks are spheres hit by each ray, rings torus occluders lit by facing, columns opaque boxes — never 2D shapes over the drawing.

**Blending.** Dark light-only canvases: `screen`, alpha = largest channel; darkening canvases normal. Light: always normal, ink solved from the seen colour (§8). Glow outlines get their own overlay SVG at the exact feature (screen in dark; part of the ink in light). Effects in front of the subject split across two canvases (§2).

**Tonemap and dither.** `tonemap`, never `clamp`; ±1 LSB animated triangular dither after tonemap, gated so empty pixels stay 0; fade waves below 2.5–5 device-px projected wavelength or they moiré.

**Render only while it matters.** Ratio cap 1.5; clear and stop below 1e-3 envelopes; `IntersectionObserver` offscreen stop; redraw on resize; gate costly terms on uniforms. A never-resting effect keeps only the shader drawing (reduced rate if slow), SVG work only on change.

**Reduced motion:** representative steady state, `uTime` frozen, event envelopes zero, redraw only on uniform change, still responsive. **Fallback:** guard `null`, mark stage `data-gl` for CSS swap, test stubbed (§9).

## 8. Light theme

Light ships: design for paper, don't convert dark glows. Anti-pattern: the Raptor's light plume (hues × fixed dark red, alpha = brightness — hottest gas darkest, "red ink smoke"). Model for non-glow light: the ripple tank's grey ink, crests to near paper-white, troughs to kit greys, writing only the change from flat water. History, ramps, faults: `webgl-light.md`, `webgl-light-recipes.md`.

### 8.1 Ink on paper

Normal-blended premultiplied, never `screen` (white over white). Nothing beats paper brightness, so light reads by **saturation and local contrast**: saturated body, pale near-white core, coloured rim; lit surfaces take a capped tint; the holding volume is darker for a physical reason (soot, refractory, deep water, shadow), never a black box.

**Design the seen colour, then solve for ink** — ramp energy to the colour paper should show, invert compositing over white (`rgb + (1 − a)`):

```glsl
vec4 inkFor(vec3 seen,float cover){
  vec3 absorbed=1.-seen;
  float a=max(max(absorbed.r,max(absorbed.g,absorbed.b)),cover);
  return vec4(vec3(a)-absorbed,a);
}
```

`cover` floors alpha at the hot end, else the pale core is transparent and reads as a hole. `vec4(colour·a, a)` also works. **One ink per kind of light**, separate accumulators stacked back-to-front (`over(top,under) = top + under*(1.-top.a)`): emission (alpha to .96–.97), surface tint (cap .5–.8), haze (`1 − exp(−density·k)`), sparks on top. Inking summed energy loses the pale core. Clamp `rgb ≤ a`, dither premultiplied rgb+alpha gated by alpha, edges exactly 0, tonemap before ramps.

### 8.2 Ink grows with light

More light = more ink; careless formulas add ink as light falls. **Fade the finished ink once** (scaling premultiplied ink is an exact monotonic crossfade from paper; build from unfaded tones). **Fade glows by energy and alpha together** (alpha alone: milky grey; energy alone: back down the ramp). **Hue at steady brightness**: divide by lit strength, blend by energy share, alpha from energy, ember-matched at low cover. **Hand-offs are premultiplied mixes**, copies gated from each other's terms. **Freeze first-light growth while falling.** Fallback handover exact (8.5).

### 8.3 A ground for the light

A glow on bare white is a stain. Cavities take a darker SVG token set (all four shade tones; `inherit` in dark), `color-mix`ed toward the light's hue by a loop-written variable so the ground warms even without WebGL. Shader-painted cavities match the SVG token exactly — probe `getComputedStyle`, pass as `fixed`, never retype. Surrounding light is a long-tail tint or the vessel reads grey. **No halos in empty air** — rim inside the body, tint on reached surfaces. **Light only where the source can see**, against the true occluder geometry.

### 8.4 Recipes by phenomenon

Hot bodies: dull red → orange → yellow → near-white, no other order; one stop table in the model, compiled to GLSL and reused in the fallback. Metal/steel indexed by brightness temperature, cooler darker rim, cream core only hottest centre, dark skin growing as it cools. Glass cherry → red → orange (red-to-white is salmon, no temperature looks like that), pale core where emission peaks. Sparks: saturated head, darker cooler tail ≥ ~1.25 device px, vanish over hotter emitters, fade by depth. Flame: saturated orange-yellow, axis-weighted, limb mantle cut, pale core at nozzle; dry jet faint blue, shock diamonds pale cream. Smoke/steam light grey by self-shadow, warmed pale amber near heat, no glow ink over it. Plasma saturated magenta-violet, pale above mid-energy, violet haze. Cherenkov cyan-blue in tinted water, pulse compressed above critical. Arc violet, pale core, warm tint ink. Exact stops/formulas: `webgl-light-recipes.md`.

### 8.5 The SVG and the fallback in light

Theme read once (build time / nearest `[data-theme]`), `uLight` fixed, light changes gated on it, dark kept working if cheap. No colour literals — tokens with dark overrides, shader constants probed (8.3). Nested-theme trap: `:not([data-theme="dark"])` matches through the light page round a dark plate; dark rule last at equal specificity, or key on the plate. Fallback: multiply saturated tints, normal-blend pale cores, same ramp as shader, saturated tokens (opacity on pale fades grey). Shape changes crossfade, weights summing to 1. No gapped strokes under translucent ink — fill the face. Handover exact: ink rising by `u` needs fallback opacity `(1 − u)/(1 − u·α)`. Every shader body has a fallback from the same data.

### 8.6 Where the ink meets a line

Ink stops at the stroke's inner edge — half the measured line weight in (0.3 vb for 0.6 px lines), full under the stroke; tints padded the same. Unstroked creases are drawn in ink (×0.72, ≥0.8 canvas px), not cleared. Supersample where neighbouring rays disagree. Out-of-frame bodies may fade from the canvas edge in screen space, edge still 0.

### 8.7 What the reviewers saw, and the fix

Fault-to-fix table (ink-smoke plume, hollow flame, pale-then-dark first light, milky fade, salmon stage, dirt sparks, halo stain, grey vessel, pale fringe, vanished dark fallback…): `webgl-light-recipes.md`.

## 8b. Shaders on a turning group

3D parts move as rigid groups (`references/3d.md`). Anchor to a part: `controller.anchor(group, restPoint, restDir)` → `{world, screen, direction}` uniforms (LED on fingertip, flame on line end). Anchor to a surface: `glslPose("Dial")`/`GLSL_TURN` + `TURN.poseUniforms(...)`, so `toDial(onFloor(vb,z))` is rest-world coordinates (oil, scorch turn with it). World stays world: smoke/sparks/oil emit at the anchor, integrate untransformed. Front-canvas occlusion by live parts: `TURN.cover(controller, [partName])` masks (exact silhouettes +0.3 vb, six polygons of ten edges; read `MAX_FRAGMENT_UNIFORM_VECTORS`, fallback below 128), `ink *= 1. - coverOf(vb, .7 * px)`. Back canvas between live layers needs no masks. Vector arrays take `Float32Array`. Fallback is `T.billboard(...)` in viewBox px — scale world sizes by `G.scaleOf(P)` (lens radius 1.1 → `r="${(1.1 * G.scaleOf(P)).toFixed(2)}"`, not `r="1.1"` pin-dot); check `--no-webgl` at 4×.

## 9. Verify

`scripts/drive.mjs` for motion, `capture.mjs` for stills (`references/verify.md`). Contact sheet across every transition, clock slowed (`["slow", 0.05]`, `--preload` for first-frame effects, `["until", …]`, idle tour held off). Numbers: uniforms/mean RGB read back in the draw's own task; hue/luminance monotonic per phase apart from bursts; edges exactly 0. Light: log ink `1 − lum(rgb + 1 − a)` per region — follows the physical quantity, no hump/dip; probe centre/rim along the ramp (blackbody order, rim cooler, no salmon), volume cross-section peaking on axis; dark path and dark-plate-in-light-page checked. 2×/4× crops at every effect/SVG meeting (8–16× ink/stroke in light), front SVG and canvas each hidden in turn. Fallback `--no-webgl`, both themes, handover filmed slowed. Reduced motion: one still frame. Console clean. Procedure/numbers: `webgl-verify.md`.

## 10. Performance

Cost ≈ pixels × samples. Measure on a real GPU (log `RENDERER`; headless may be SwiftShader) before shipping heavier than the examples; cut samples, then `maxRatio`. Bound marches, start at the ground hit, gate terms on uniforms. Two canvases = two passes; clear the idle one. Don't animate `uTime` needlessly. Idle loop stopped — 60 fps with nothing happening is a bug. Example costs: `webgl-verify.md`.

## Detail Files

- `~/workspace/custom-skills/anatomy/references/webgl-examples.md` — Raptor/ripple layer stacks, full API contract, minimal page code. Open when splitting layers or copying the page.
- `~/workspace/custom-skills/anatomy/references/webgl-craft.md` — §7 rules with the bug, values and fix behind each. Open when an effect pops, is cut, bands, or won't rest.
- `~/workspace/custom-skills/anatomy/references/webgl-light.md` — conversion history, ink ramps/cover, ink-growth cases, ground tokens, fallback/stroke detail. Open when designing ink on paper.
- `~/workspace/custom-skills/anatomy/references/webgl-light-recipes.md` — per-phenomenon stops/formulas and the reviewer fault table. Open when inking a specific phenomenon in light.
- `~/workspace/custom-skills/anatomy/references/webgl-verify.md` — verification procedure and example costs. Open when verifying or costing a shader figure.
