# Ko-fi Drive delivery for digital packs

## Choose the delivery route

- Try the Ko-fi ZIP upload once in the device browser when the phone is online.

- Switch to Deliver from your own link after one failed ZIP attach or a Cloudflare block.

- Stop retrying the browser file picker once the switch is made.

- Tell the user that buyers will receive the Drive link instead of a Ko-fi server file.

## Upload and share the ZIP files

- Upload each ZIP file to Google Drive before you open the Ko-fi product form.

- Before sharing, tell the user who will get which access and wait for their yes.

- After approval, set each Drive file to public link access and open the link yourself to confirm it downloads.

- Keep the Drive file names matched to the product titles so each link goes to the right product.

- Record each product title and Drive link in the batch manifest file.

## Publish and verify each product

- Open the Ko-fi shop in `browser.browse` and create one product per pack.

- Paste the matching Drive share link into the Deliver from your own link field.

- Set the price to 5 dollars and publish the product.

- Reopen the shop listing and confirm the product shows as live with the link attached.

- Report the live count and the product URLs to the user after the batch finishes.

## Available connectors

- Use `muse.connector_search` to find the Google Drive connector for uploading ZIP files and setting public share links.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [Ko-fi shop](https://ko-fi.com/tenguu0/shop) for publishing digital products and checking live listings. Carry the product title, the 5 dollar price and the Drive share link into `browser.browse` and verify the product shows as live with the link attached.

## Alternatives for better results

- Upload the ZIP through the Ko-fi browser form when the device browser accepts the file on the first try.

- Publish the same pack on Gumroad or Payhip when those stores accept the file and the user wants wider distribution.
