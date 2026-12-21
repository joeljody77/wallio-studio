# Wallio Studio for Home Assistant

Make your house the centre of Energy Pulse. Create matching Day and Night images with your AI assistant, drop them into Home Assistant, then approve them on your Wallio tablet.

## Install

You’ll need Home Assistant Core 2026.12.3 or later, an administrator account, and a Wallio **Owner** build with **Receive from Home Assistant**. Sign the tablet in to the same Home Assistant server. Back up Home Assistant before installing custom integrations.

1. **[Open Wallio Studio in Marketplace](https://my.home-assistant.io/redirect/marketplace_repository/?owner=joeljody77&repository=wallio-studio&category=integration)** or **[open in HACS](https://my.home-assistant.io/redirect/hacs_repository/?owner=joeljody77&repository=wallio-studio&category=integration)**. Add the custom repository if prompted and download Wallio Studio.
2. Restart Home Assistant Core.
3. **[Add the Wallio Studio integration](https://my.home-assistant.io/redirect/config_flow_start/?domain=wallio_studio)** and confirm. Refresh your browser to see **Wallio Studio** in the sidebar. If you already have a Wallio Studio entry, keep it and skip this step.

If the first link doesn’t open the listing, go to HACS or Marketplace, open the menu and select **Custom repositories**. Enter `https://github.com/joeljody77/wallio-studio`, choose **Integration**, then add and download Wallio Studio. This is a custom repository. No YAML or separate desktop software is required.

## Connect your AI assistant once

Use an assistant and plan that support both remote MCP tools and image generation in the same conversation. In the assistant’s connector settings, add a remote MCP server named **Wallio** with no authentication. Use this public address.

```text
https://wallio-connect-owner.wallio-owner-updates.workers.dev/mcp
```

The connector supplies public artwork instructions. It needs no photo, home address, password, Home Assistant URL or tablet code. Keep these out of connector settings. There’s no need to expose Home Assistant to the internet or enable its MCP server.

## Make your house

1. Crop out faces, addresses, number plates and neighbours. Share only a photo you’re comfortable sending to your AI provider. Select **Wallio** in the assistant, attach your photo and ask **“Use this image for my house in Pulse.”**
2. Open **Wallio Studio** in the Home Assistant sidebar. Drop each result into its Day or Night frame, or click the frame and paste. You can also choose a saved file. Transparent PNG works best. Use a separate still PNG, JPEG or WebP per frame, up to 8 MiB, 4096 pixels per side and 8 megapixels each.
3. On your tablet, open **Energy Pulse** → tap the house → **Receive from Home Assistant**. Leave it open.
4. Match the code in Home Assistant to the tablet, then select **Send for review**. If the codes don’t match, cancel. Each session lasts five minutes and accepts one pair.
5. Check both images on the tablet and approve them. **Undo last pair** can restore the previous pair.

## Privacy and troubleshooting

- Your AI provider processes the photo according to its own policies. The sidebar contacts Home Assistant only. It does not fetch image links or transmit photos to the public connector.
- Use a trusted browser and Home Assistant server with HTTPS. The browser re-encodes the images and encrypts the pair for the selected tablet. Home Assistant relays the encrypted data over your existing connection. The integration keeps temporary routing information in memory and saves no images. Home Assistant or proxy debug logs may contain encrypted traffic.
- Only admins can use the panel, list waiting tablets or send a pair. The integration also registers a read-only Home Assistant tool for artwork instructions. It takes no arguments and cannot read home data or send files.
- If no tablet appears, check the server, admin access and network connection. Reopen the receive screen for a fresh code. A successful send still requires approval on the tablet.
- After updating, restart Core and refresh the sidebar. If you need help, [open an issue](https://github.com/joeljody77/wallio-studio/issues) with the versions and steps to reproduce. Leave out photos, codes, credentials and raw logs.
