# Wallio Studio for Home Assistant

Create matching Day and Night images for your Energy Pulse house or a dashboard background. Use your own image-generating AI assistant, drop the results into Home Assistant and approve them on your tablet.

## Install

You’ll need Home Assistant Core 2026.12.3 or later, an administrator account, and a Wallio **Owner** build with **Receive from Home Assistant**. Sign the tablet in to the same Home Assistant server. Back up Home Assistant before installing custom integrations.

1. **[Open Wallio Studio in Marketplace](https://my.home-assistant.io/redirect/marketplace_repository/?owner=joeljody77&repository=wallio-studio&category=integration)** or **[open in HACS](https://my.home-assistant.io/redirect/hacs_repository/?owner=joeljody77&repository=wallio-studio&category=integration)**. Add the custom repository if prompted and download Wallio Studio.
2. Restart Home Assistant Core only if the installer requests it.
3. **[Add the Wallio Studio integration](https://my.home-assistant.io/redirect/config_flow_start/?domain=wallio_studio)** and confirm. Refresh your browser to see **Wallio Studio** in the sidebar. If you already have a Wallio Studio entry, keep it and skip this step.

If the first link doesn’t open the listing, go to HACS or Marketplace, open the menu and select **Custom repositories**. Enter `https://github.com/joeljody77/wallio-studio`, choose **Integration**, then add and download Wallio Studio. This is a custom repository. No YAML or separate desktop software is required.

Already installed? In Wallio Owner 1.0.121 or later, open **Settings → Wallio Studio → Check for updates in Marketplace**. Sign in to the correct Home Assistant instance as an administrator, review the version and approve the update there. Keep the existing integration entry. Restart only if prompted, then refresh the sidebar.

## Connect your AI assistant once

Use an assistant and plan that support both remote MCP tools and image generation in the same conversation. In the assistant’s connector settings, add a remote MCP server named **Wallio** with no authentication. Use this public address.

```text
https://wallio-connect-owner.wallio-owner-updates.workers.dev/mcp
```

The connector supplies public artwork instructions. It needs no photo, home address, password, Home Assistant URL or tablet code. Keep these out of connector settings. There’s no need to expose Home Assistant to the internet or enable its MCP server.

## Identify your tablet

In Wallio Owner 1.0.121 or later, open **Settings → Wallio Studio → Name this tablet**. Choose a short name such as Kitchen. You can copy your Intercom name without changing it. Save a blank name to return to code only.

During a receive session, administrators can see the optional name beside the code in Studio v0.4.0. Always match the code, even if the name looks right. Names can repeat. Choose a non-sensitive label. It goes to your connected Home Assistant, never to the public artwork connector.

## Dashboard backgrounds and matching clocks

1. Select Wallio in your assistant and ask **“Make day and night backgrounds for my Wallio dashboard with a lighthouse by the sea.”** Mention portrait for a vertical screen. No photo or screenshot is needed.
2. Open the dashboard you want to change on the tablet. Go to **Settings → Wallio Studio → Dashboard backgrounds → Receive backgrounds**. If the option is missing, update Wallio Owner first.
3. Choose **Dashboard backgrounds** in the Home Assistant sidebar panel. Drop or paste one full, opaque scene into each frame. The landscape and portrait previews show approximate crops. The tablet gets the full prepared images.
4. Choose the matching code and **Send for review**. On an older tablet that only reports a code, first check that **Receive backgrounds** is open. A Pulse house receiver cannot apply a dashboard wallpaper.
5. On the tablet, compare **Before**, **Day** and **Night**. Adjust the crop and shading, optionally match one Minimal clock, then select **Apply both**. Return here to adjust or undo. Your other dashboards and Energy Pulse house keep their own artwork.

## Energy Pulse

1. Crop out faces, addresses, number plates and neighbours. Share only a photo you’re comfortable sending to your AI provider. Select **Wallio** in the assistant, attach your photo and ask **“Use this image for my house in Pulse.”**
2. Open **Wallio Studio → Energy Pulse** in the Home Assistant sidebar. Drop each result into its Day or Night frame, or click the frame and paste. You can also choose a saved file. Transparent PNG works best.
3. On your tablet, open **Energy Pulse** → tap the house → **Receive from Home Assistant**. Leave it open.
4. Match the code in Home Assistant to the tablet, then select **Send for review**. If the codes don’t match, cancel. Each session lasts five minutes and accepts one pair.
5. Check both images on the tablet and approve them. **Undo last pair** can restore the previous pair.

## Privacy and troubleshooting

- Both destinations accept separate still PNG, JPEG or WebP files up to 8 MiB, 4096 pixels per side and 8 megapixels each. Each prepared PNG must fit 1600 × 1200 pixels and 4 MiB. If preparation fails, try a smaller image.
- Older Owner builds can keep using Energy Pulse. If an older installer flags a version mismatch during first setup, update the Owner app or use the Marketplace link above. Keep existing entries. With Studio v0.3.0, the same Day and Night boxes serve both destinations. Start from the correct receive screen on the tablet.

- Your AI provider processes the photo according to its own policies. The sidebar contacts Home Assistant only. It does not fetch image links or transmit photos to the public connector.
- Use a trusted browser and Home Assistant server with HTTPS. The browser re-encodes the images and encrypts the pair for the selected tablet. Home Assistant relays the encrypted data over your existing connection. The integration keeps temporary routing information in memory and saves no images. Home Assistant or proxy debug logs may contain encrypted traffic.
- Only admins can use the panel, list waiting tablets or send a pair. The integration also registers two read-only Home Assistant tools for artwork instructions. They take no arguments and cannot read home data or send files.
- If no tablet appears, check the server, admin access and network connection. Reopen the receive screen for a fresh code. A successful send still requires approval on the tablet.
- After updating, restart Core only if requested and refresh the sidebar. If you need help, [open an issue](https://github.com/joeljody77/wallio-studio/issues) with the versions and steps to reproduce. Leave out photos, codes, credentials and raw logs.
