# Craft

How a figure reads as a crafted object, not a diagram; every rule came from a figure a demanding reviewer rejected or approved. Long recipes live in the detail files at the end (sections 3 and 8); this page holds the governing rules.

## 1. What "crafted" means

The approved figures share five qualities.

1. **A real object you could build**, named at a glance (test rig, dial indicator, chest of drawers, gantry plotter, lock), invented for the subject, never traced.
2. **Many small, precise parts.** Inline: 30–60 solids, 300–500 paths; a hero with genuinely more parts carries more (desk computer ~85 solids; Raptor ~270 in 478 depth-sorted items). Every part rests on another, aligns to neighbours, has a job. Density from structure (feet, rails, stops, bushings, knobs), not texture.
3. **Volume.** Parts have real thickness, sides shaded in four tones, lighter tops, bevels that catch light, and a soft halo underneath.
4. **Calm.** Thin 0.6 px lines and a restrained palette. One lit accent tells the eye where to look. Motion is eased and slow enough to follow.
5. **Truth.** The readout shows live, correct numbers, and the motion follows the real model: springs with real stiffness, true sizes and thresholds.

## 2. Anti-patterns

Reviewers rejected each of these:

- **Abstract stacks** (floating plates/slabs/tiles for "layers"): make them drawers, trays in a rack, plates on guide pillars, or cards in a holder.
- **One big plain slab:** break it into base, carriage and parts; add a groove, screws, a ruler and a label plate.
- **Blueprint furniture** (leader lines, numbered balloons, dimension arrows, hatching, dashed hidden edges, floating labels) belongs in the legend and caption, not the drawing. **Wireframes** — see-through boxes showing back edges — likewise.
- **Lines that stop in mid-air:** guide fans, connectors ending short of a part, a crease stopping before the silhouette corner. Every line must land on something.
- **Colour everywhere.** Monochrome unless colour is the subject: one lit accent, true RGB only for colour channels. A fluid is not colour by default — oil, water and coolant are tints of the figure's own inks, and the `--no-webgl` fallback draws the same tint the shader does (a blind-test bench's saturated-orange oil with a grey fallback was rejected).
- **Text in the drawing:** at most one tiny engraved label (`FaceText`); the rest goes in card corners, legend or caption.
- **Copying a reference:** take mood and finish, then invent the object. **Raw pointer jumps:** ease everything.
- **Pipes through pipes.** Lines through ducts and each other — "which makes no sense" — at close zoom, however fine at 1×. Every pipe/cable keeps clear of all but its own connection, crossings draw in true depth order, and `kit/audit.mjs` proves both (section 8).
- **Textures that stop:** bolt rows ending mid-surface, a bell shaded as staircase tone blocks, a box seam inset 6 from its corners, a manifold line inset 4, ticks with no ruler, ribs 2 short of their seams, a braid dashed down a hose centreline breaking at chunk joints. Shade curves smoothly; a texture ends on a real edge or fades — "we'd rather fade them out at the end than an instant stop" (sections 3, 8). `node scripts/lines.mjs page.html` fails line ends that touch nothing (`verify.md`, "Line ends").
- **Shaders that pop or are cut:** colour changing instantly "as if cut out", a glow ending in a straight line at the canvas edge. Every shader term rides an envelope to zero before any bound (`webgl.md`, section 7).
- **Stand-in shapes** recorded to quiet the audit (a 0.45-thick disc at each of five overlapping rod tips; a sliver for a rod sunk into its cylinder head) while the lit rod notched every 12 units as it moved. Record the true shape; the audit fails recorded shapes covering under 60% of the drawing. A rod out of a gland is one rod (section 3).
- **Dark-theme glows pasted on white.** Light ships (section 7). Darkening a dark glow gave "red ink smoke", outline flames, dirt-like sparks, salmon glass, grey fades, cavities heavier as fire died. On paper light reads through saturation and a darker physical ground (`webgl.md`, section 8).
- **Fixing one close-up by eye** breaks another frame or theme: the Raptor's hand-set keys looked right at 1× with 323 depth-order problems. Measure (section 8), then look.

## 3. Parts vocabulary, with recipes

`P` is the projection, `k` the kit (`import * as k from "./iso-kit"`); heights in world units, z up. Full recipes with dimensions and draw order (base plate, ruler/label, seams, rod, rails/carriage, post/clamp, knob, spring, dial, drawer, turntable, perforations, lamp/probe/finger) are in `references/craft-parts.md`. Rules applying everywhere:

- **Ticks are rooted** on a ruler strip or dial face, growing from its edge (`topTicks` `edge` on/within 1 unit of the strip edge; `sideTicks` `top` at the face's top edge). Marks on a bare plate float. Only label-plate rule lines (standing for printed text) may stop on a bare face: pass `free: true`.
- **A seam wraps the box** (`k.sideSeam` as the slab's `inner`, with the slab's `steps`): round the visible corners, ending on the silhouette edges, like `sideArc`. A one-face line runs full edge to edge, never inset. Slots/vents are closed outlines with no ends.
- **A rod out of a gland is one rod**, built at full length (visible plus stroke) with `G.rodOut`, clipped at the gland face by a clip that stays put (`data-hold` + `holdStill`), recorded `A.slide` so the audit stretches rather than translates it; same helper retracts. Faint seal ring at the gland face. Overlapping copies notch the outline as they move — never.
- **Springs split for painter's order:** back coil, rod, front coil; rebuild per frame as it compresses — cheap.

## 4. Tones

| Element | Tone |
|---|---|
| Base, feet, floors | `lo` |
| Structure: posts, rails, frame, carriage, case | `mid` |
| The subject: the thing being explained | `hi` |
| The part the reader should watch now | `lit` (one only) |
| Grooves, inset outlines, floor grid | `faint` |
| Minor ticks | `lo` |
| Major ticks | `mid` |
| Zero mark, pointer line | `hi` |
| Screws and rivets | dots `mid` at 0.4–0.55 |
| Crease (top/side join) | `faint` (default), `lo` on hi parts |

`lit` gets a white edge and lighter top: the moving subject, plunger, picked drawer.

## 5. Painter's order

- Base first, then everything resting on it; within a level sort by `depthOf(centre, P)` ascending, far before near.
- **Split wrapping parts:** back half, inner part, front half. Test rig: back frame bars → rods with back coil halves → carriage → glass → front coil halves → front bars → dial.
- **Moving parts** draw at their slot inside a moving `<g transform>`. If one can pass both in front of and behind a neighbour, split the neighbour or bound the motion so the order never changes.
- **Stepped surfaces:** taller steps further back, so a probe on a lower step is never hidden by a taller one in front.
- A vertical part through a horizontal one (post through clamp) draws in two segments, below and above.
- **A clip cut is an edge.** Where a clip ends one part against another, make its section flush with the joint plane and draw a stroked edge along the cut moving with the clip (`data-clip`). The plasma cutter's cable-chain run drawn 26 units into its loop's hollow on an unstroked cut is a line stopping in mid-air; re-ordering keys cannot fix it, the loop's end face really is behind the run.
- **Dense figures settle keys from geometry.** Past a few dozen overlapping parts hand-set biases fight. Give every item its true shape; `kit/audit.mjs` measures which surface is nearer at each overlap and `orderKeys` raises each key just enough (`kit.md`, section 12). What it cannot satisfy interlocks and needs a split. The first Raptor's hand keys left 190 pairs wrong assembled, 133 apart; measured keys took both to zero.
- **Crossings sort per chunk.** `tubePieces` chunks each carry their own depth, so one line passes in front of one part and behind the next; at a screen crossing the nearer chunk draws later. Break long chunks at a crossing (`breaks`) when a chunk also runs behind the other line elsewhere.

## 6. Camera and composition

- Default azimuth 45°, elevation 30°; rotate azimuth 35–60° so the mechanism face points at the viewer (test rig 57°, long side). Raise elevation to look into something open (ripple tank 44°: water surface and paper beneath both read).
- Fit: `fitProjection(boxCorners(...) ∪ tallest points, width, height, { pad: 24–34, azimuth })`; viewBoxes typically 600 × 340–380.
- Object fills 55–65% of the card, air around it, clear of corner labels, sizes consistent across a set.
- Check phones (390 px) still read; if parts shrink too far, scale the SVG to ~110–118% in an `overflow: hidden` card with negative margin (`stretch.css`, test-rig example).

## 7. Themes

`ISO_CSS` defines tokens on `.iso`, dark by default, `.iso[data-theme="light"]` for light; every fill and stroke reads a token. **Paper** (`--anatomy-paper`) equals the card colour, so fills hide what is behind without patches. **Shades:** four steps, darkest (0, facing away) to lightest (3), about 3% apart in luminance. **Lines:** dark `hi` near-white, `faint` barely above paper; light inverts. **Halo:** blurred dark fill under the base, strong in dark, about 30% in light.

**Light ships** — every site figure and its shaders, whatever the token default. Design light first, keep dark working where cheap — seven dark-plate shader conversions taught:
- **Every colour is a token**, light value plus dark override (`.x { --x: … }`, `.iso[data-theme="dark"] .x { --x: … }`); a shader reads the same token (`webgl.md`, section 8.3). A typed-in colour is a theme bug waiting.
- **Cavities get their own token set** (furnace mouth, ladle, cutaway vessel, water column, duct window): darker for soot, depth, shadow. Redefine paper/face/top, the four shades and line tones to darker warmer or bluer greys, keep all tones for form, mix toward the light's hue by a live-written variable, `inherit` in dark. Glows get a ground without a black box.
- **Nested themes:** `.iso:not([data-theme="dark"]) .x` also matches through a light page around a dark plate. Order the dark rule after the light, or key on the plate's own theme.
- **Opacity fades pale colour to grey:** anything fading by opacity in light gets a saturated token, tints multiply-blended so lines beneath stay visible.

## 8. Round parts and pipes

Engines, pumps, valves, lamps, instruments: mostly turned parts and pipes, built along any axis by `kit/lathe.mjs` and `kit/tube.mjs` (`references/kit.md`, sections 10–11; `examples/raptor-engine/build.mjs` has every recipe working). Full detail is in `references/craft-round-pipes.md` and `references/craft-clearance-harness.md`. Governing rules:

- **Think in meridians.** A turned part is its half-section `[s, r]` list turned with `G.solidOf`. Radius jumps make machining creases; smooth knots (`[s, r, 1]`) draw none and shade smoothly. A waisted body (throat, spool) is never hulled — fill its concave silhouette as a surface, or it reads as a straight cone with a pale strip and a seam stopping short. Curved-surface seams are `arcOf` arcs passed as the solid's `inner`, ending at the limb. A long body cuts into `bandsOf` bands sharing one surface and outline so each depth-sorts against wrapping pipes; a ring around a band splits it (band, ring, band). An open end is a `ringBand` lip, filled void, inward arc, bolt dots.
- **Parts land on round bodies properly.** A flange's back face sits on the route end, bolt circle on the viewer face (skipped edge-on); a boss is at least as wide as its flange or the flange floats at the rim. A flat flange on a curve gaps at the rim (sagitta); beyond ~0.15 it sits on a saddle pad cut to the host, recorded `cut`/`seated`, inside one host band, off the silhouette — and the pad belongs to the host's assembly, so exploding doesn't carry its cut base away as a shard. A plug carries igniter line or exciter cable, never both. A valve is a bulged lathe on a straight leg, pipe gapped under it, actuator perpendicular to the pipe. A volute wraps its housing tangentially, clear of the skin.
- **Pipes bend; they don't kink.** Straight legs between real ports, filleted ~2.6 × radius, ending on a flanged port or a terminal dot on a block, with real fittings: clamp/weld bands, bellows where it must flex, a valve where flow is controlled. Few sizes, tellable apart: ducts r 5–8, feed r 2–4, sense r 0.9–1.5, cables r 0.5–0.65.
- **Route big lines first**, then feed, sense, cables. Leave each port straight along its normal, long enough for flange plus bend. Legs follow structure (parallel, or round the body on a ring at skin clearance); a far-side line goes round the back or side, never diagonally across the front. Prefer legs across the screen — toward the viewer they project short and their turns cusp. Leave straight room for fittings. A last leg must not run along a rod/post/rail on screen or its fitting reads as plugged into it (check every pose). Crossings: once, on straights, clear angle, well separated in depth. Where something wraps a pipe the pipe is gapped there, a piece ending on each face; as one chunk it is both behind and in front of the collar and no key orders it.
- **Nothing is sunk into anything.** Contacts are flat-on-flat, tangent, or a rim on a round body; a sunk part is both in front of and behind its host. Tees are spheres sized `R ≥ sqrt(a² + b²)`; branches leave from a tee or saddle, never bare skin; joint flanges meet face to face; struts end in ball joints (flats or coaxial knuckles where they move); everything is held back to the stand — a clamp touching only its cable floats.
- **Prove clearance, don't eyeball it.** ~1.5 radii from centreline to anything but its own connection. Record a true shape for every item and tube as you build (`A.recorder`, helpers recording so nothing escapes), settle with `A.settle(R, P)` over assembled, apart and every explode frame, end with `A.auditOrExit(R, P)` and run `node build.mjs --audit` to zero on every line. An interlock is a geometry bug (split, gap, tangent), never biased away. The audit also fails screen folds (bend pinching under twice the tube's screen radius — elbow ball at the port, bend facing the viewer, or moved port) and crowding (a bend/end/fitting/clamp on another line's outline reads as a joint at any depth — reroute to a clear straight crossing or ≥1 px gap, 2 for a clamp; excuse only after an 8× look). First Raptor: 54 clearance problems (39 pass-throughs), 323 depth-order; these rules took both to zero.
- **Curved shading smooth, textures end cleanly.** Smooth shading on every curve (facet tone only on a cylinder); tone bands born at zero width and tapering; one monotone curve for shape and shading, analytic profile plus derivative for any body larger than a fitting, or bands stall and lurch. Outlines are analytic ellipses, not facet polygons. Ribs end on seams at the same `s` (`ribsOf(…, { seams: true })`) or fade; side-limited ribs/bolts fade toward the turn, cut-off chosen by how the feature faces (up-facing rows seen all round take `all: true`). Pipe texture comes from `tubePieces(…, { rings })` by arc length, never a dashed centreline. Tube stripes run through chunk joints and over end ellipses; chunk-drawn marks compute from the whole route and extend past joints. Check 4× at bends, tees, bellows, flanges.
- **Harnesses run in lanes** on a ring round the body, entering in order (innermost fed nearest the front, no drop crossing), leaving outermost first, climbing beside a pipe, branching short to plugs, clamped at regular angles with cables gapped through clamps. Ends land on connectors/plugs/sensors/valve lids/bulkheads — terminal dot if staying with its assembly, connector shell if on another. Build the readout count from the route list: the first Raptor claimed 8 cables, drew 11.

## 9. Exploded views

An exploded view earns its place when parts are the explanation (what feeds what, in what order):
- Choose the assemblies the real thing comes apart into (the Raptor has 11), not single solids.
- Move each along its real disassembly direction until its silhouette clears neighbours: down-axis for stacked stages, radially for side units.
- Every part keeps a home. Bridging parts (actuators, cables) go with the assembly they stay attached to and apart still end on something of their own: flange, coupling nut, connector shell. Strut ends are ball studs on hosts, rod leaving with its assembly; saddle pads stay on hosts. Mark ends that come off their mount (`free: [true, false]`); audit `looseEnds` fails any other end touching nothing of another owner apart, and lists the free ones as choices.
- Highlight ≠ motion: a chamber-bolted sensor highlights with the plumbing but rides the chamber's spring (`ride`/`data-ride`), else it slides along and sinks into its mount mid-flight.
- Vectors and stagger so nothing passes through anything in any frame (`references/motion.md`); the audit replays every spring frame, opening, closing and reversing halfway.
- Legend lists assemblies as numbered buttons (`01 Gimbal and thrust puck`…) selecting like hover. Springs/stagger/re-sorting: `references/motion.md`.

## 10. Screens and things on faces

A screen/dial/display is drawn in its face's plane (`examples/desk-computer/`):
- **The face plane.** `sideMatrix([0, y], 0, P, "left")` maps local `(x, −z)` onto the vertical face at `y`; draw glow, scanlines, marks, `<text>`, cursor in those flat coordinates inside that `<g transform>`.
- **A recess.** Clip to the rounded outline (`clipPath`, same plane); inner sides are quads from face to face moved `depth` back, shaded by facing (tops `iso-top`); outline `lo` on the face, `faint` at the back.
- **Face motion** is a face-coordinate transform (CRT power-off: scale about centre to a line, then a dot, beam line, fading dot).
- **Machine-displayed text** is part of the object, not a label. Fit it in the screen's type: cap height ~0.55 of window height, widest string ever shown (`8.88` plus longest unit) fitting width with ~a tenth of height as margin, clipped to the window. A flow meter's 5.6 px digits in a 12.8 × 8 window crossed the border and hit the unit label.
- **Content through an opening** (sight glass, gauge window) sits behind the face: draw inner walls face-to-back-plane shaded by facing, clip content to the opening plane and its own. Bare face inside reads as a hole drawn on the surface. Shader behind an opening: `webgl.md`, section 5.

## 11. Shaders

Fire, exhaust, water, caustics, real lamp light, steam: a WebGL layer *inside* the drawing, world space, same camera, between back and front SVG. `references/webgl.md` has the layer stack, camera contract, craft rules (nothing pops, no hard cut-offs, tonemap/dither, blending per theme) and verification; this page still governs the SVG around it. Its section 8 is the shipping light theme: inks solved from the colour paper should show, ink growing with light, dark physical ground per glow, recipes (hot metal, glass, sparks, flame, steam, plasma, Cherenkov), fallback matching the shader.

## Detail Files

- `~/workspace/custom-skills/anatomy/references/craft-parts.md` — full section 3 recipes, dimensions and draw order (base, ruler/label, seams, rod, rails/carriage, post/clamp, knob, spring, dial, drawer, turntable, perforations, lamp/probe/finger). Open with `muse.read` before building parts.
- `~/workspace/custom-skills/anatomy/references/craft-round-pipes.md` — section 8 detail: meridians, flange/boss/saddle/valve/volute, pipe routing, contacts. Open with `muse.read` for round parts and pipes.
- `~/workspace/custom-skills/anatomy/references/craft-clearance-harness.md` — section 8 detail: clearance audit step by step, curved shading/textures, harness lanes. Open with `muse.read` to prove pipes/cables.
