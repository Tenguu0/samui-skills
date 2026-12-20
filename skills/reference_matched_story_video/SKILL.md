# Reference-Matched Story Video

## Lock the reference and story context

- Research the reference, tools and visual method before building, and read the closest existing animation or video skill first with `muse.skill_search`.

- Watch the reference video to the end before building, and when the new direction replaces a format that already publishes well, watch the published videos in that proven format first. Record the cast, which character belongs in which place, the scene list and the camera moves, so one character is not reused everywhere the story needs other people.

- When the user says to match the old or proven format, audit one published video element by element before rebuilding and report that inventory first. Cover the fixed bands, titles and labels, caption or karaoke treatment, progress element, scene order and seconds per scene, what actually moves, total duration against the platform cap, and exactly when a character appears, how large it is, and when it must be absent. If the format note cannot be found, reconstruct it from that audit and save it as the canonical note before the next batch, instead of building from memory and letting the user ask whether the notes were lost.

- Let the proven format inventory override generic motion defaults in this skill. A format whose scenes and character are deliberately still, with movement carried by captions, progress and transitions, passes by matching that stillness, and a character who appears only when the narration names people or a legend must not be added to every scene or upgraded into a different character style. Apply the anatomy, walking and travel gates below only where the reference itself moves that way or the user explicitly asks for a new direction.

- Write down what the reference actually does well, including character proportions, line weight, background richness, camera movement, cut rhythm and how much of the frame stays in motion.

- Measure the reference where you can instead of describing it from memory, and record the numbers beside the same measurements for your sample.

- Understand the story context before choosing shots, including who acts, what changes, what each subject looks like in real life and which details a viewer will judge first.

- Stop and change method when the chosen tool can only produce flat primitives or generic shapes for a subject that needs organic form, volume or recognisable likeness.

- Lock the agreed character model, background style and scene list as named benchmark assets once the user approves a sample. Build from those exact assets, verify they still exist before any rebuild or storage cleanup, and keep them until the final version is uploaded and verified. A build that quietly drifts to a different model, one scene instead of the agreed scenes, or a deleted benchmark fails before rendering starts.

## Prove likeness in stills before rendering

- Build representative still frames for every main subject, setting and hero moment before any full render or long chunked render.

- Place each still beside the reference or a real subject reference at the same size, and compare silhouette, proportions, surface detail, spacing and background density.

- Check subject likeness as its own gate, such as grain shape, plant density, animal anatomy, clothing, tools and the distance between repeated elements.

- For a recurring character in a style that shows anatomy, prove an anatomy sheet in close crops before any scene work. For a deliberately flat proven-format character, prove that exact flat model, size and appearance triggers instead. In the anatomy case, check curved human proportions rather than a boxy body, neck and collar, sleeve ending where the hand begins, fingers instead of a pasted shape, knees that bend only as walking and kneeling require, footwear that fits the character and setting, and a readable expression. Clothing must move with the limb under it, and a standing character rests with arms in a natural line.

- Give every scene a detail budget across foreground, midground, background and sky or ceiling, and reject frames with large empty areas the reference would fill.

- Blend characters into the scene with matching light, shadow, outline weight and scale, and reject a flat sticker look on a rich background.

- Show the stills for approval when the user asked for preview first, and do not spend hours rendering a look that has not passed this gate.

## Design shots from the context

- Give each shot a distinct perspective, distance or subject focus that follows from the story beat, and avoid returning to the same framing in an alternating pattern.

- Prefer continuous camera movement over repeated hard cuts when the reference does, and keep the camera path smooth with eased starts and stops.

- Where the reference moves, keep the main subject visibly alive with purposeful movement, breathing, blinking, expression or environmental motion, and reject a static subject carried only by camera bounce. Where the proven format is deliberately still, match its stillness instead.

- Check water, ground and furniture contact in stills so bodies sit, float, sink or stand at the depth the story requires.

- Vary composition length with the beat instead of forcing every shot to one fixed duration, while keeping the overall rhythm close to the reference.

- Where the reference travels, move the character through the place instead of swaying in place over a still background. The background, parallax or camera must show travel between story places, transitions must be motivated by that travel or a deliberate cut, and no character teleports into a different background.

## Sample motion and render in resumable chunks

- Render a short motion sample from the approved stills and check flicker, invented limbs, body growth, sliding feet and camera jumps before committing to the full video.

- Where the video moves, make the motion sample carry its hardest movement, usually walking. A deliberately still proven format needs a caption, transition and timing sample instead. Check a frame sequence for feet landing on the ground line with contact shadow, knees and arms bending in the walk cycle, sleeves and hands moving together, and background movement matching the stride. Floating feet, a stiff horse riding bob, idle swaying and leftover shadow or ghost shapes from an earlier version each fail the sample.

- Verify that any claimed GPU or remote render path is actually engaged before reporting its speed, and report CPU rendering plainly when that is what ran.

- Split long renders into numbered resumable chunks with saved state, so a restart loses at most one chunk instead of the whole render.

- Verify chunk frame counts and a few boundary frames when assembling, and keep the assembly inputs until the final file is checked.

- Deliver the preview at a phone friendly size such as 720p unless the user asked for the full master first, and keep the master file available separately. Check the assembled duration against the format and platform cap before sending the preview, and trim the script or scene list to fit instead of letting the user catch an overlong cut.

## Judge visual and technical quality separately

- Score visual parity against the reference separately from technical checks, because loudness, black frames and motion percentage can all pass on a video that still looks wrong.

- Watch the preview from start to finish and name the exact frames or shots that fail likeness, richness, blending, camera or story clarity.

- Report honestly when the result is merely decent rather than equal to the reference, and keep searching for a better method instead of presenting it as finished.

- Iterate on the failing still or motion sample first, then re-render only after the corrected sample passes the same side by side gate.

- Treat repeated rejection of the same anatomy or motion fault as a method failure, not a cue for another near identical preview. After the same class fails twice, stop the preview loop, search for a better animation tool or skill and prove it on the sample, or revert to the proven published format and say so plainly. Sending preview after preview for the user to enumerate the same hands, feet and grounding faults is the failure this gate exists to prevent.

- Present the result with the reference comparison, the checks that passed, the known gaps and the next concrete fix, without claiming quality the frames do not show.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Build two short variants with different tools or styles and keep only the one that wins the side by side reference comparison.

- Simplify the story to subjects the chosen method can render convincingly, rather than forcing a subject whose likeness keeps failing.

- Reuse approved characters, sets and camera moves as named components so the next video starts from proven material instead of from zero.
