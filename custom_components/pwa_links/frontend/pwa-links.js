/**
 * Extract a safe same-origin navigation path from a `?ha_protocol=web+homeassistant://...` URL.
 * Returns null if the URL does not contain a valid `web+homeassistant://` payload.
 */
export function parseProtocolPath(rawUrl) {
  if (!rawUrl) return null;
  let parsed;
  try {
    parsed = new URL(rawUrl, "http://localhost");
  } catch {
    return null;
  }
  const raw = parsed.searchParams.get("ha_protocol");
  if (!raw) return null;
  const match = /^web\+homeassistant:\/\/(.*)$/i.exec(raw.trim());
  if (!match) return null;
  const rest = match[1].replace(/^\/+/, "");
  return `/${rest}`;
}

function initPWALinks() {
  if (window.__haPWALinksLoaded) return;
  window.__haPWALinksLoaded = true;

  function navigateFromLaunchUrl(rawUrl, replace) {
    const path = parseProtocolPath(rawUrl);
    if (!path) return;
    const current = `${window.location.pathname}${window.location.search}${window.location.hash}`;
    if (current === path) return;
    if (replace) {
      window.history.replaceState(null, "", path);
    } else {
      window.history.pushState(null, "", path);
    }
    window.dispatchEvent(new Event("location-changed"));
  }

  // Handle cold-start launches opened directly at /?ha_protocol=...
  navigateFromLaunchUrl(window.location.href, true);

  // Handle focus-existing PWA launches without reloading the Home Assistant SPA.
  if (window.launchQueue?.setConsumer) {
    window.launchQueue.setConsumer((launchParams) => {
      if (launchParams?.targetURL) {
        navigateFromLaunchUrl(launchParams.targetURL, false);
      }
    });
  }
}

if (typeof window !== "undefined") {
  initPWALinks();
}
