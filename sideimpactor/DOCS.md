# Side Impactor

Home Assistant add-on wrapper for [Side Impactor](https://github.com/lbr77/SideImpactor),
a browser-based IPA signing and installation page.

Side Impactor is a static frontend plus a WISP relay that reaches the Apple
signing endpoints. The add-on builds the upstream frontend and runs both
components in one container.

## Requirements

- A desktop browser with WebUSB support (Chrome or Edge).
- Access over HTTPS, or through `http://localhost`. WebUSB and WebAssembly
  crypto require a secure browser context, so opening the add-on by a plain
  `http://<LAN-IP>:3000` address is not sufficient for signing.
- An iPhone connected by USB with Trust and Developer Mode enabled.

Home Assistant Ingress is intentionally not enabled. Side Impactor uses absolute
asset and WebSocket paths, and WebUSB is not available in the ingress iframe.
Use the exposed port with a TLS reverse proxy instead.

## Setup

1. Start the add-on and open port `3000`.
2. Put an HTTPS reverse proxy in front of `http://<home-assistant-host>:3000`
   if Home Assistant is not already reachable over HTTPS for this port.
3. Open the add-on in Chrome or Edge over HTTPS.
4. Pair the iPhone over WebUSB, sign in with an Apple Account, then sign and
   install an IPA.

The WISP relay is limited to the Apple hosts and port used by the upstream
Cloudflare Worker. It is not an open proxy.

## Data and updates

The add-on keeps no application data. It follows the upstream `main` branch
commit. Add-on versions use the upstream commit date plus a wrapper revision,
for example `2026.7.29-1`. The repository sync workflow updates
`upstream.env`, `config.yaml`, and `CHANGELOG.md`, and publishes a matching
multi-architecture image.

## Options

| Option | Default | Description |
| --- | --- | --- |
| `TZ` | `Asia/Shanghai` | Container time zone |
| `env_vars` | empty | Extra environment variables; internal `PORT` and `TZ` cannot be overridden here |

## Limitations

- The add-on does not include Home Assistant Ingress support.
- Only Chrome and Edge on desktop provide the WebUSB API used by the page.
- The iPhone must remain connected over USB during pairing, signing, and
  installation.
