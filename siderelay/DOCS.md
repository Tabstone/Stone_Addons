# SideRelay

Home Assistant add-on wrapper for the [SideRelay](https://github.com/arkemys-consulting/SideRelay)
Docker portal. Use it to browse compatible app catalogues, install IPAs on an
iPhone or iPad, and renew signatures while the add-on stays running.

This add-on wraps the upstream Docker image. The macOS app, Xcode-based
helper, iPhone companion, and Apple TV companion are not part of the Docker
build.

The add-on is distributed as a prebuilt multi-architecture image. The upstream
project publishes Docker images as release archives rather than registry
images, so the repository workflow builds the wrapper from the matching
`docker-v*` release archive.

## Access

The portal listens on port `18785` and uses host networking so it can reach
Bonjour and Tailscale device addresses on the LAN.

On first start, SideRelay creates a portal access key at:

```text
/addon_configs/<full-addon-identifier>/secrets/portal-password
```

Read it from the Home Assistant host and use it on the sign-in screen. The
actual add-on directory usually has a repository prefix; use the path shown in
Home Assistant rather than the bare `siderelay` slug.

SideRelay uses the `crypto.subtle` browser API for protected operations. Open
the portal over HTTPS, or through `http://localhost` with an SSH tunnel, when
your browser requires a secure context.

## Data

| Upstream Docker volume | Home Assistant path | Contents |
| --- | --- | --- |
| `/var/lib/siderelay` | `/config/data` | Database, IPA library, IPA Inbox, Store data |
| `/var/lib/siderelay-secrets` | `/config/secrets` | Service encryption key and portal access key |

Inside the container `SIDERELAY_DATA_DIR` and `SIDERELAY_SECRETS_DIR` point
directly to `/config/data` and `/config/secrets`. The IPA Inbox is
`/config/data/IPA-Inbox`. The service runs as UID/GID `10001`, matching the
upstream image.

Keep both directories when upgrading. To migrate an existing Docker
deployment, stop the container and copy the two upstream volumes into
`data/` and `secrets/` under the add-on configuration directory before
starting the add-on.

## Options

| Option | Default | Description |
| --- | --- | --- |
| `TZ` | `Asia/Shanghai` | Container time zone |
| `MDNS` | `true` | Enable Bonjour discovery inside the container |
| `WEB_BIND` | `0.0.0.0` | Portal bind address; host networking exposes port `18785` |
| `env_vars` | empty | Extra upstream environment variables, for example Tailscale or companion settings |

Companion and discovery variables such as `SIDERELAY_COMPANION_OWNER`,
`SIDERELAY_COMPANION_ADDRESS`, and `SIDERELAY_DISCOVERY_*` can be supplied
through `env_vars`. The macOS helper features still require a Mac running the
upstream helper.

## First start

1. Start the add-on.
2. Open the portal on port `18785` and sign in with the generated access key.
3. Import a Remote Pairing file under **Devices**, or add a reachable device IP.
4. Connect an Apple Account under **Apple Accounts**.
5. Add or download an IPA and install it on the device.
6. Enable Auto-Refresh for apps that should stay signed.

For devices outside the local network, connect both the Home Assistant host and
the iPhone or iPad to Tailscale and ensure the device's Remote Pairing port is
reachable.

## Updates

Add-on versions follow the upstream Docker release with a wrapper revision,
for example `1.28.10-1`. The repository sync workflow checks the
`docker-v*` GitHub releases, updates `upstream.env`, `config.yaml`, and
`CHANGELOG.md`, and publishes a matching multi-architecture image.

## Limitations

- Home Assistant Ingress is not enabled; the portal uses absolute
  `/_siderelay/` paths.
- Host networking exposes the portal on the Home Assistant host's LAN
  interfaces. Keep the access key private and do not expose port `18785`
  directly to the internet.
- Apple TV installation and refresh require the upstream macOS helper and are
  not available from this Linux add-on alone.
