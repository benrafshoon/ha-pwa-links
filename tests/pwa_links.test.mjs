import assert from "node:assert/strict";
import test from "node:test";
import { parseProtocolPath } from "../custom_components/pwa_links/frontend/pwa-links.js";

test("parseProtocolPath extracts safe same-origin paths from web+homeassistant launches", () => {
  assert.equal(
    parseProtocolPath(
      "https://ha.example.com:8124/?ha_protocol=web%2Bhomeassistant%3A%2F%2Fdashboard-tv"
    ),
    "/dashboard-tv"
  );
  assert.equal(
    parseProtocolPath(
      "https://ha.example.com:8124/?ha_protocol=web%2Bhomeassistant%3A%2F%2F%2Fdashboard-tv%2F0%3Fa%3D1%23top"
    ),
    "/dashboard-tv/0?a=1#top"
  );
  assert.equal(
    parseProtocolPath("https://ha.example.com:8124/?ha_protocol=web%2Bhomeassistant%3A%2F%2F"),
    "/"
  );
  assert.equal(parseProtocolPath("https://ha.example.com:8124/?homescreen=1"), null);
  assert.equal(
    parseProtocolPath("https://ha.example.com:8124/?ha_protocol=https%3A%2F%2Fevil.com"),
    null
  );
});
