# R18 pack QC and mosaic handoff

## Guard the reference before you spend coins

- Use Tsubaki.3 Flash for PixAI generation and treat 4000 coins per batch as the limit even on High Priority.

- Use Free Generation first until the free quota is exhausted and switch to coins only after that.

- Attach the standing Silver Downer Smart Reference image to every generation batch.

- Stop the batch and report the missing reference when the Smart Reference is not visibly attached.

- Never generate a batch without the reference because a wrong character wastes the whole batch.

## Check anatomy and keep only QC pass images

- Inspect every generated image for anatomy before you count it toward the pack.

- Delete every image with bad anatomy and do not keep it to reach a target count.

- Keep duplicate themes when the anatomy is clean and the image passes QC.

- Record each kept image with its theme and batch so the pack count can be verified later.

- Report the final pack as the kept SFW count plus the kept R18 count and name every dropped image.

## Hand mosaicking to the user and hold BOOTH

- Never mosaic an image yourself and never build a BOOTH ZIP from a mosaic you made.

- Ask the user to mosaic and wait for his mosaic files before you build the BOOTH ZIP.

- Verify each user mosaic file matches its original image and covers the full contact area.

- Hold the BOOTH listing as private or unpublished when no user mosaic file exists yet.

- Build the BOOTH ZIP only from the verified user mosaic files and replace any earlier ZIP that used a self made mosaic.

## Publish and verify each store

- Publish the pack on itch.io and Patreon from the QC pass files while BOOTH waits for the user mosaic.

- Set the itch.io price and adult classification from the live listing and verify the listing is public after you save.

- Reopen each BOOTH listing and confirm the Private banner is gone and the price and cart button are live before you report it published.

- Send screenshots in JPG when the user must upload them from a phone gallery.

- Report each store separately with its live link and its pack count.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [PixAI](https://pixai.art/) for generation with the Smart Reference attached. Carry the model name and the reference image into the browser task and verify the reference is visibly attached before you start a batch.

- [BOOTH](https://booth.pm/) for the mosaic ZIP listing. Carry the user mosaic ZIP and the pack price into the browser task and verify the listing shows no Private banner after publish.

- [itch.io](https://itch.io/) for the pack listing. Carry the ZIP, cover and JPG screenshots into the browser task and verify the listing is public with the saved price and description.

## Alternatives for better results

- Publish on itch.io and Patreon first and keep BOOTH private until the user mosaic arrives so the pack still ships on time.

- Regenerate only the dropped theme with the reference attached when a batch loses an image to bad anatomy.
