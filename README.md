# PWA Links for Home Assistant (`ha-pwa-links`)

Registers a `web+homeassistant://` custom protocol handler and `focus-existing` launch handler in Home Assistant's Web App Manifest (`/manifest.json`), with a minimal frontend handler so external links open directly in an installed Chrome/Edge PWA window—reusing an existing window without a full page reload, or opening a new PWA window if none is open.

## Setup

<!-- ha-marketplace:exclude-start -->
### Home Assistant Marketplace (Custom Repository)

1. Open **Settings → Marketplace** in Home Assistant, add `benrafshoon/ha-pwa-links` as a custom **Integration** repository, and install **PWA Links**.
2. Restart Home Assistant.

### Manual installation

1. Copy `custom_components/pwa_links` into your Home Assistant `custom_components/` directory and restart Home Assistant.
<!-- ha-marketplace:exclude-end -->

### Enable the integration

1. Either add **PWA Links** via **Settings → Devices & Services → Add Integration**, or add `pwa_links:` to `configuration.yaml`.
2. Reinstall (or refresh) your Home Assistant Chrome/Edge PWA so the browser registers `web+homeassistant://` with the OS.

## Usage

Open any Home Assistant path using `web+homeassistant://`:

```text
web+homeassistant://dashboard-tv
web+homeassistant://lovelace/0
```
