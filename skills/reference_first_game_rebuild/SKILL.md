# Reference-First Game Rebuild

## Study the whole reference before building

- Search with `muse.skill_search` for the named reference and the game type, then read the closest skills in full before writing code. Read a reference skill such as the Epic Seven reference skill for its measured numbers instead of re-deriving or copying them here.

- Collect reference screenshots for every main screen the game will have, covering title and loading, lobby, battle, formation, hero cards, summon, shop, inventory, stage list, profile and settings where they apply.

- Measure each reference screen instead of describing it from memory, recording figure height as a share of screen height, horizon position, menu widths, panel placement, icon size and where the clean centre sits.

- Write the study down as one checklist per screen before building, including grounding, pose, facing direction, icon style, colour blending with the background and what the reference never shows.

- Treat reference art as pattern only and never copy its assets, names or icons into the game.

- Research quality gates and genre element completeness as their own references, not only reference screenshots. Derive the pass and fail gates for layout, interaction, performance and element coverage yourself from those references and the best internal asset before previewing, and turn every user correction into a permanent gate the same day so the user never has to enumerate the same fault class twice.

- Verify a found reference actually matches the composition the user asked for before presenting it. After two misses, stop searching blindly and ask a companion model or the user for an example instead, and attach reference images directly in chat rather than only linking the page that made them.

## Choose real tools before building, and prove provenance

- Research the tool or engine for each visual job before building it, covering figure generation, skeletal or frame animation, skill and light effects, particles, icons and backgrounds. Do this unprompted, not after the user spots a weak effect and asks for a tool.

- Treat a hand sliced image rig, shifted cutouts, flat vectors, procedural medallions and plain colour overlays as failed work when they are the final figure, movement, icon or effect. Replace them with a real animation tool, effect engine, shader, particle system or generated art that blends into the scene.

- Keep a provenance note per asset class naming the tool that actually produced it. When the user asks whether a tool was used, answer from that note honestly instead of describing the intended method.

- Prove movement and effects with a short video of the real build, since a still screenshot cannot show a stiff rig, a frozen icon or a plain overlay pretending to be light.

## Complete the whole surface before previewing

- Build every screen on the checklist in one pass, including screens nobody has asked about yet and the profile with player ID, intro story and tutorial when the game needs them.

- Keep one consistent figure across lobby, cards and poster facing front, with the battle view facing sideways, and match each class animation to its role so a mage casts in place instead of lunging like a warrior.

- Ground every figure, chair and table on the floor with contact shadow at the touch point, relaxed individual poses instead of stiff identical ones, and brightness blended into the background instead of pasted on top.

- Polish icons, logo, loading poster and card backgrounds to the same premium level as the lobby, with a full screen poster rather than a boxed one.

## Check the build against the reference

- Build the audit as one coverage matrix before checking, with every screen, element, system, figure, control, mode and stage as a row and the gates that apply to it as columns. Mark each cell pass, fail or not tested with its evidence, meaning a screenshot, video, measurement or simulation result, and treat not tested as fail. Audit the whole matrix in one sweep and never audit one element at a time or sample a few screens and call the rest checked.

- Screenshot every screen at phone size in every orientation the game supports, including deep panels, modals and detail views, plus close crops of feet, chair legs and other contact points, and view each one with `muse.read` before sending anything.

- Compare each screenshot side by side with the matching reference screen and score grounding, proportions, pose, icon quality, centre cleanliness and background blending separately from console errors and load success.

- Compare the new version against the best version of each screen the user has seen and revert any screen that got worse, since a lobby regression costs more trust than a slow improvement.

- Check that every named system is reachable, usable, stocked with its items or data and actually used somewhere in play, and that every bar, label and panel justifies its place with a function the player needs. Remove or rebuild dead systems, text only items, duplicate bars and labels with no use instead of leaving them for the user to ask about.

- Run the quality control and bug searching skills and tools that fit the build as the actual checking engine, and record in the matrix which skill or tool produced which evidence. Reading a skill, naming it in a brief or intending to use it does not count as using it. When a skill or tool cannot produce a passing result, add or switch tools or ask a companion model for help before falling back to a manual edit.

- Give the final build a checker pass separate from the builder pass, using a separate agent where one is available and otherwise a fresh pass that treats the build as unknown. The checker re-screenshots and replays from the matrix rather than trusting the builder report, since the builder marking its own work is how known faults reached the user labelled as checked.

- Fix every checklist failure you can see yourself and re-screenshot, repeating until no known shortcomings remain. Do not send a progress report or preview while fixable shortcomings are still known, and finish the fixes first instead of making the user enumerate them. Report early only a blocker that needs the user, or a short honest status when the user explicitly asks where things stand.

- Hold the whole preview on one failed or untested matrix cell, since a working click or zero console errors never overrides a visual, balance or completeness failure.

- Sweep the whole surface, not only the screens changed this version, for banned elements, leftover text or panels from older versions, framework defaults, boxed portraits outside the places the user allows them, decorative circles or boxes, missing feet or furniture, and controls whose icon promises a different destination than they open. A rule the user stated once applies to every screen from then on without being restated.

- Click every visible control at phone size and confirm it responds and opens what its icon and label promise, with no dead, frozen or misrouted buttons, and confirm an old save still loads into the new build.

- Check geometry on the final screenshots, not only in code. Overlapping buttons or plates, a portrait or boss overflowing its bar, stray figures or emoji with no function on that screen, and any element covering a face or an important bar each fail the screen. Sweep every figure in the roster for cut hands or limbs, visible slices, mixed facing directions within one context, inconsistent figure and head scale across the roster and against opposing heroes, blur at display size and on zoom, and a figure that lands off centre or unanchored after a swap.

- Playtest interaction state, not only first opens. Scrolling must not trigger the control under the finger, every menu and panel must open again after closing, scrolling inside a panel must not dismiss it or lose the place, every scroll region must reach its end and keep its position after opening and closing a detail, and developer or demo modes, settings and adjust controls must actually change what they promise. Retest every element and every stage after fixes before calling the build deploy ready, including that assets do not download again on repeat visits.

- Playtest balance with simulated or actual runs at low, mid and maximum progression instead of judging numbers by eye. Check summon rates and pity against the written rates, damage against health so battles last a sensible number of turns at each level, turn order, difficulty gating so low levels cannot clear upper stages and full upgrades still face a challenge, daily limits and whether the modes hold more than a few minutes of play. Derive the target numbers from the reference study and record the measured results in the matrix.

- Measure performance on the heaviest screens at low end phone size before claiming the game is light, covering load time, frame rate during battle and card heavy screens, and total asset weight. Virtualise or lazy load long card grids and compress assets with a real tool when a screen is heavy, then measure again and report the numbers.

- Present one finished full review rather than a stream of small versions for the user to correct one by one. Use two or three or more labelled contact sheets covering every screen including deep panels, modals and detail views, so the user can revise everything ugly without playing an unfinished build, plus the reference points it now matches and the completed audit matrix with its evidence. Show a partial preview only when the user asked for that specific screen.

## Hold deploy until the user says so

- Keep the build local and undeployed until the user explicitly says deploy for this build, even when a previous version was deployed or a deploy would be quick.

- Treat a preview approval as approval of the preview only, and ask for the deploy decision as its own step when the user is ready.

- Report finished progress by what changed on screen against the reference, not by version number, so a small step is never dressed up as a large one.

- After an approved deploy, open the exact link the user will use and verify it serves the new version at phone size, including any file count or hosting limit that could silently keep the old build live. Never claim a deploy reached the user from a local build or an upload receipt alone.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Test the best tool or asset pack candidate on one screen against the checklist before adopting it everywhere.

- Study a second reference game for screens the first reference covers weakly, and record which reference governs each screen so the styles do not fight.

- Prototype the riskiest screen, usually the lobby, as a still composition first and only build the rest once its grounding and proportions pass.
