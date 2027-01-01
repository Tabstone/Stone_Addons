# Changelog

## 0.10.1-1

- Sync upstream image [ghcr.io/bitxeno/atvloadly:v0.10.1](https://github.com/bitxeno/atvloadly/pkgs/container/atvloadly).
- Upstream project: [bitxeno/atvloadly](https://github.com/bitxeno/atvloadly).
- Upstream release: [v0.10.1 - tvOS 17.4+](https://github.com/bitxeno/atvloadly/releases/tag/v0.10.1).
- Upstream changelog summary:
  - **i18n**: Shorten Russian IPA URL install mode label &nbsp;-&nbsp; by @akorshun in https://github.com/bitxeno/atvloadly/issues/391...
  - **plumesign**: Bump to v2.7.1-patch.27 for UISupportedDevices removal and fix -20970 &nbsp;-&nbsp; by @rounder-moss[bot] and **bitxeno** in...
  - > **macOS install**
  - >
  - > Homebrew: `brew install --cask bitxeno/tap/atvloadly`
  - >

## 0.10.0-1

- Sync upstream image [ghcr.io/bitxeno/atvloadly:v0.10.0](https://github.com/bitxeno/atvloadly/pkgs/container/atvloadly).
- Upstream project: [bitxeno/atvloadly](https://github.com/bitxeno/atvloadly).
- Upstream release: [v0.10.0 - tvOS 17.4+](https://github.com/bitxeno/atvloadly/releases/tag/v0.10.0).
- Upstream changelog summary:
  - > [!WARNING]
  - > This version no longer supports the `Lockdown` protocol. For devices still using the `Lockdown` connection method, please re-pair and connect, or continue to use the older...
  - >
  - > 本版本已不再支持 `Lockdown` 协议。仍在使用该连接方式的设备，请重新配对连接，或继续使用旧版 v0.9.x。
  - **docker**: Remove usbmuxd and libimobiledevice dependencies &nbsp;-&nbsp; by @bitxeno in https://github.com/bitxeno/atvloadly/issues/388...
  - Add Apple Vision Pro (visionOS) support &nbsp;-&nbsp; by @gnanten and @cursoragent in https://github.com/bitxeno/atvloadly/issues/385...

## 0.9.6-1

- Sync upstream image [ghcr.io/bitxeno/atvloadly:v0.9.6](https://github.com/bitxeno/atvloadly/pkgs/container/atvloadly).
- Upstream project: [bitxeno/atvloadly](https://github.com/bitxeno/atvloadly).
- Upstream release: [v0.9.6 - tvOS 17.4+](https://github.com/bitxeno/atvloadly/releases/tag/v0.9.6).
- Upstream changelog summary:
  - **login**: Disable the 2FA dialog after a failed login &nbsp;-&nbsp; by @MrAlexJRoberts and **Alex Roberts** in https://github.com/bitxeno/atvloadly/issues/375...
  - **notify**: Use the custom name of an app that failed &nbsp;-&nbsp; by @MrAlexJRoberts and **Alex Roberts** in https://github.com/bitxeno/atvloadly/issues/377...
  - **plumesign**: Bump to v2.7.1-patch.24 for Apple login -29004 &nbsp;-&nbsp; by @bitxeno [<samp>(3fd4a)</samp>](https://github.com/bitxeno/atvloadly/commit/3fd4a7a)
  - **settings**: Keep a symlinked settings.json &nbsp;-&nbsp; by @MrAlexJRoberts in https://github.com/bitxeno/atvloadly/issues/376...
  - **web**: Load languages on demand &nbsp;-&nbsp; by @MrAlexJRoberts in https://github.com/bitxeno/atvloadly/issues/365...
  - > **macOS install**

## 0.9.5-1

- Sync upstream image [ghcr.io/bitxeno/atvloadly:v0.9.5](https://github.com/bitxeno/atvloadly/pkgs/container/atvloadly).
- Upstream project: [bitxeno/atvloadly](https://github.com/bitxeno/atvloadly).
- Upstream release: [v0.9.5 - tvOS 17.4+](https://github.com/bitxeno/atvloadly/releases/tag/v0.9.5).
- Upstream changelog summary:
  - **login**: Delete invalid anisette data on -29004 &nbsp;-&nbsp; by @bitxeno [<samp>(5394f)</samp>](https://github.com/bitxeno/atvloadly/commit/5394fa4)
  - **plumesign**: Bump to v2.7.1-patch.23 for fix -20970 error &nbsp;-&nbsp; by @bitxeno [<samp>(b9b03)</samp>](https://github.com/bitxeno/atvloadly/commit/b9b03f4)
  - > **macOS install**
  - >
  - > Homebrew: `brew install --cask bitxeno/tap/atvloadly`
  - >

## 0.9.3-1

- Sync upstream image [ghcr.io/bitxeno/atvloadly:v0.9.3](https://github.com/bitxeno/atvloadly/pkgs/container/atvloadly).
- Upstream project: [bitxeno/atvloadly](https://github.com/bitxeno/atvloadly).
- Upstream release: [v0.9.3 - tvOS 17.4+](https://github.com/bitxeno/atvloadly/releases/tag/v0.9.3).
- Upstream changelog summary:
  - **docker**: Let CONFIG_FILE choose the server's config file &nbsp;-&nbsp; by @MrAlexJRoberts in https://github.com/bitxeno/atvloadly/issues/333...
  - **server**: Allow listening on a Unix socket &nbsp;-&nbsp; by @MrAlexJRoberts in https://github.com/bitxeno/atvloadly/issues/337...
  - **web**: Use relative URLs so the UI works under a path prefix &nbsp;-&nbsp; by @MrAlexJRoberts in https://github.com/bitxeno/atvloadly/issues/336...
  - **avahi**: Stop resolving our own host name when discovery starts &nbsp;-&nbsp; by @MrAlexJRoberts in https://github.com/bitxeno/atvloadly/issues/335...
  - **deps**: Build with Go 1.27 and update modules with security fixes &nbsp;-&nbsp; by @MrAlexJRoberts in https://github.com/bitxeno/atvloadly/issues/330...
  - **docker**: Unpack usbmuxd2 outside /tmp &nbsp;-&nbsp; by @MrAlexJRoberts in https://github.com/bitxeno/atvloadly/issues/331...

## 0.9.2-1

- Sync upstream image [ghcr.io/bitxeno/atvloadly:v0.9.2](https://github.com/bitxeno/atvloadly/pkgs/container/atvloadly).
- Upstream project: [bitxeno/atvloadly](https://github.com/bitxeno/atvloadly).
- Upstream release: [v0.9.2 - tvOS 17.4+](https://github.com/bitxeno/atvloadly/releases/tag/v0.9.2).
- Upstream changelog summary:
  - **server**: Expose --listen-addr flag and LISTEN_ADDR env var &nbsp;-&nbsp; by @maxexcloo in https://github.com/bitxeno/atvloadly/issues/329...
  - **install**: Unify temporary files under work_dir/tmp &nbsp;-&nbsp; by @rounder-moss[bot] in https://github.com/bitxeno/atvloadly/issues/328...
  - **plumesign**: Bump to v2.7.1-patch.19 for fail early when device is registered as iPod &nbsp;-&nbsp; by @bitxeno...
  - **docker**: Bind compose data volume to ./data &nbsp;-&nbsp; by @bitxeno [<samp>(cae11)</samp>](https://github.com/bitxeno/atvloadly/commit/cae1148)
  - > **macOS install**
  - >

## 0.9.1-1

- Sync upstream image [ghcr.io/bitxeno/atvloadly:v0.9.1](https://github.com/bitxeno/atvloadly/pkgs/container/atvloadly).
- Upstream project: [bitxeno/atvloadly](https://github.com/bitxeno/atvloadly).
- Upstream release: [v0.9.1 - tvOS 17.4+](https://github.com/bitxeno/atvloadly/releases/tag/v0.9.1).
- Upstream changelog summary:
  - **activity**:
  - Add paginated install history viewer &nbsp;-&nbsp; by @m4d4g4sk4r and **Claude Opus 5.5** in https://github.com/bitxeno/atvloadly/issues/315...
  - **app**:
  - Add app data backup and restore &nbsp;-&nbsp; by @bitxeno in https://github.com/bitxeno/atvloadly/issues/324...
  - **locale**:
  - Add German (de) translation &nbsp;-&nbsp; by @MrDoZo and **Claude Opus 5.5** in https://github.com/bitxeno/atvloadly/issues/322...

## 0.9.0-1

- Sync upstream image [ghcr.io/bitxeno/atvloadly:v0.9.0](https://github.com/bitxeno/atvloadly/pkgs/container/atvloadly).
- Upstream project: [bitxeno/atvloadly](https://github.com/bitxeno/atvloadly).
- Upstream release: [v0.9.0 - tvOS 17.4+](https://github.com/bitxeno/atvloadly/releases/tag/v0.9.0).
- Upstream changelog summary:
  - **account**:
  - Add custom nicknames for Apple ID accounts &nbsp;-&nbsp; by @veaceslavmafteiaevoluta in https://github.com/bitxeno/atvloadly/issues/305...
  - Warn that deleting an App ID only frees a slot on paid accounts &nbsp;-&nbsp; by @bitxeno [<samp>(cbbb3)</samp>](https://github.com/bitxeno/atvloadly/commit/cbbb3d1)
  - **i18n**:
  - Add Arabic localization &nbsp;-&nbsp; by @A-AL-ANAZI in https://github.com/bitxeno/atvloadly/issues/309 [<samp>(a4546)</samp>](https://github.com/bitxeno/atvloadly/commit/a454658)
  - Improve Avahi discovery cancellation and reconnection lifecycle &nbsp;-&nbsp; by @YellowNest in https://github.com/bitxeno/atvloadly/issues/303...

## 0.8.9-1

- Sync upstream image [ghcr.io/bitxeno/atvloadly:v0.8.9](https://github.com/bitxeno/atvloadly/pkgs/container/atvloadly).
- Upstream project: [bitxeno/atvloadly](https://github.com/bitxeno/atvloadly).
- Upstream release: [v0.8.9 - tvOS 17.4+](https://github.com/bitxeno/atvloadly/releases/tag/v0.8.9).
- Upstream changelog summary:
  - **account**:
  - Show App IDs used by each app and the remaining budget &nbsp;-&nbsp; by @veaceslavmafteiaevoluta in https://github.com/bitxeno/atvloadly/issues/302...
  - Resize App ID dialog, improve mobile layout and add App ID deletion &nbsp;-&nbsp; by @bitxeno [<samp>(84c5c)</samp>](https://github.com/bitxeno/atvloadly/commit/84c5c7f)
  - **locale**:
  - Add French (fr) translation &nbsp;-&nbsp; by @FreeFlex3244 in https://github.com/bitxeno/atvloadly/issues/300...
  - Add Italian (it) translation &nbsp;-&nbsp; by @veaceslavmafteiaevoluta in https://github.com/bitxeno/atvloadly/issues/301...

## 0.8.8-1

- Sync upstream image [ghcr.io/bitxeno/atvloadly:v0.8.8](https://github.com/bitxeno/atvloadly/pkgs/container/atvloadly).
- Upstream project: [bitxeno/atvloadly](https://github.com/bitxeno/atvloadly).
- Upstream release: [v0.8.8 - tvOS 17.4+](https://github.com/bitxeno/atvloadly/releases/tag/v0.8.8).
- Upstream changelog summary:
  - **device**: Accept on-link LAN addresses outside RFC 1918 &nbsp;-&nbsp; by @rounder-moss[bot] in https://github.com/bitxeno/atvloadly/issues/290...
  - **install**: Use selected endpoint for AFC preflight &nbsp;-&nbsp; by @YellowNest in https://github.com/bitxeno/atvloadly/issues/291...
  - > **macOS install**
  - >
  - > Homebrew: `brew install --cask bitxeno/tap/atvloadly`
  - >

## 0.8.7-1

- Sync upstream image [ghcr.io/bitxeno/atvloadly:v0.8.7](https://github.com/bitxeno/atvloadly/pkgs/container/atvloadly).
- Upstream project: [bitxeno/atvloadly](https://github.com/bitxeno/atvloadly).
- Upstream release: [v0.8.7 - tvOS 17.4+](https://github.com/bitxeno/atvloadly/releases/tag/v0.8.7).
- Upstream changelog summary:
  - Reset home view after pairing &nbsp;-&nbsp; by @dnicolson in https://github.com/bitxeno/atvloadly/issues/287...
  - Height of service status &nbsp;-&nbsp; by @dnicolson in https://github.com/bitxeno/atvloadly/pull/282 [<samp>(831e7)</samp>](https://github.com/bitxeno/atvloadly/commit/831e7a5)
  - **docker**: Bump plumesign to v2.7.1-patch.12 to process the s2k_fo SRP password &nbsp;-&nbsp; by @bitxeno...
  - **login**: Link to login error help after a failed login &nbsp;-&nbsp; by @bitxeno [<samp>(d4b93)</samp>](https://github.com/bitxeno/atvloadly/commit/d4b936c)
  - **device**: Log device forget requests &nbsp;-&nbsp; by @bitxeno [<samp>(9e073)</samp>](https://github.com/bitxeno/atvloadly/commit/9e073a3)
  - > **macOS install**


## 0.8.6-1

- Sync upstream image [ghcr.io/bitxeno/atvloadly:v0.8.6](https://github.com/bitxeno/atvloadly/pkgs/container/atvloadly).
- Upstream project: [bitxeno/atvloadly](https://github.com/bitxeno/atvloadly).
- Upstream release: [v0.8.6 - tvOS 17.4+](https://github.com/bitxeno/atvloadly/releases/tag/v0.8.6).
- Upstream changelog summary:
  - **device**: Allow deleting any connected device from a dots menu &nbsp;-&nbsp; by @bitxeno in https://github.com/bitxeno/atvloadly/issues/280...
  - **home**: Offer certificate selection on refresh &nbsp;-&nbsp; by @bitxeno in https://github.com/bitxeno/atvloadly/issues/281...
  - **ui**: Add a phone drawer for navigation and device management &nbsp;-&nbsp; by @bitxeno in (#279)
  - > **macOS install**
  - >
  - > Homebrew: `brew install --cask bitxeno/tap/atvloadly`


## 0.8.5-1

- Sync upstream image [ghcr.io/bitxeno/atvloadly:v0.8.5](https://github.com/bitxeno/atvloadly/pkgs/container/atvloadly).
- Upstream project: [bitxeno/atvloadly](https://github.com/bitxeno/atvloadly).
- Upstream release: [v0.8.5 - tvOS 17.4+](https://github.com/bitxeno/atvloadly/releases/tag/v0.8.5).
- Upstream changelog summary:
  - **settings**: Add debug mode option &nbsp;-&nbsp; by @bitxeno [<samp>(761c9)</samp>](https://github.com/bitxeno/atvloadly/commit/761c98a)
  - **auth**: Bump plumesign to v2.7.1-patch.11 for login 403 &nbsp;-&nbsp; by @bitxeno [<samp>(95a81)</samp>](https://github.com/bitxeno/atvloadly/commit/95a81c8)
  - **discovery**: Stop idle Avahi dispatch on D-Bus disconnect &nbsp;-&nbsp; by @xcy960815 [<samp>(ea13e)</samp>](https://github.com/bitxeno/atvloadly/commit/ea13e19)
  - **install**: Report timeouts after upload without retrying the transfer &nbsp;-&nbsp; by @xcy960815 and **xcy960815** in https://github.com/bitxeno/atvloadly/issues/276...
  - **locales**: Align Serbian debug mode label with Latin variant &nbsp;-&nbsp; by @bitxeno [<samp>(80784)</samp>](https://github.com/bitxeno/atvloadly/commit/80784ae)
  - **login**: Re-enable submission on a new 2FA prompt &nbsp;-&nbsp; by @xcy960815 [<samp>(a015d)</samp>](https://github.com/bitxeno/atvloadly/commit/a015dda)


## 0.8.4-1

- Sync upstream image [ghcr.io/bitxeno/atvloadly:v0.8.4](https://github.com/bitxeno/atvloadly/pkgs/container/atvloadly).
- Upstream project: [bitxeno/atvloadly](https://github.com/bitxeno/atvloadly).
- Upstream release: [v0.8.4 - tvOS 17.4+](https://github.com/bitxeno/atvloadly/releases/tag/v0.8.4).
- Upstream changelog summary:
  - **install**: Filter devices by type &nbsp;-&nbsp; by @bitxeno [<samp>(8884a)</samp>](https://github.com/bitxeno/atvloadly/commit/8884aba)
  - **device**:
  - Load manual devices at startup with zeroconf disabled &nbsp;-&nbsp; by @bitxeno in https://github.com/bitxeno/atvloadly/issues/262...
  - Bump plumesign to v2.7.1-patch.10 for correct device platform &nbsp;-&nbsp; by @bitxeno [<samp>(159a9)</samp>](https://github.com/bitxeno/atvloadly/commit/159a9b9)
  - **i18n**:
  - Preserve the selected UI language across reloads &nbsp;-&nbsp; by @xcy960815 in https://github.com/bitxeno/atvloadly/issues/269...


## 0.8.3-1

- Sync upstream image [ghcr.io/bitxeno/atvloadly:v0.8.3](https://github.com/bitxeno/atvloadly/pkgs/container/atvloadly).
- Upstream project: [bitxeno/atvloadly](https://github.com/bitxeno/atvloadly).
- Upstream release: [v0.8.3 - tvOS 17.4+](https://github.com/bitxeno/atvloadly/releases/tag/v0.8.3).
- Upstream changelog summary:
  - **install**: Add custom app icons for iOS installs &nbsp;-&nbsp; by @bitxeno in https://github.com/bitxeno/atvloadly/issues/260...
  - **update**: Implement release check and notification system with UI banner &nbsp;-&nbsp; by @Kayull in https://github.com/bitxeno/atvloadly/issues/258...
  - **home**:
  - Display custom app icon and downscale large uploads &nbsp;-&nbsp; by @bitxeno [<samp>(a5c85)</samp>](https://github.com/bitxeno/atvloadly/commit/a5c856c)
  - **install**:
  - Let /api/install target iPhone and iPad without device_id &nbsp;-&nbsp; by @arditti and **Claude Opus 5.5**...


## 0.8.2-1

- Sync upstream image [ghcr.io/bitxeno/atvloadly:v0.8.2](https://github.com/bitxeno/atvloadly/pkgs/container/atvloadly).
- Upstream project: [bitxeno/atvloadly](https://github.com/bitxeno/atvloadly).
- Upstream release: [v0.8.2 - tvOS 17.4+](https://github.com/bitxeno/atvloadly/releases/tag/v0.8.2).
- Upstream changelog summary:
  - **home**: Open source dialog from the update-available badge &nbsp;-&nbsp; by @bitxeno [<samp>(c2afd)</samp>](https://github.com/bitxeno/atvloadly/commit/c2afd38)
  - **settings**: List and reset anisette data from the engine &nbsp;-&nbsp; by @bitxeno [<samp>(7b241)</samp>](https://github.com/bitxeno/atvloadly/commit/7b24117)
  - **app**: Confine deletion to the app's storage directory &nbsp;-&nbsp; by @YellowNest in https://github.com/bitxeno/atvloadly/issues/244...
  - **coreadi**: Stage both libraries before replacing installed files &nbsp;-&nbsp; by @YellowNest in https://github.com/bitxeno/atvloadly/issues/243...
  - **device**: Reload manual devices without copying sync.Map &nbsp;-&nbsp; by @YellowNest in https://github.com/bitxeno/atvloadly/issues/241...
  - **screenshot**: Bound base64 decoding memory &nbsp;-&nbsp; by @YellowNest in https://github.com/bitxeno/atvloadly/issues/242...


## 0.8.1-1

- Sync upstream image [ghcr.io/bitxeno/atvloadly:v0.8.1](https://github.com/bitxeno/atvloadly/pkgs/container/atvloadly).
- Upstream project: [bitxeno/atvloadly](https://github.com/bitxeno/atvloadly).
- Upstream release: [v0.8.1 - tvOS 17.4+](https://github.com/bitxeno/atvloadly/releases/tag/v0.8.1).
- Upstream changelog summary:
  - **desktop**:
  - Add native server port editor &nbsp;-&nbsp; by @bitxeno [<samp>(bed8b)</samp>](https://github.com/bitxeno/atvloadly/commit/bed8bc9)
  - Add open-at-login setting &nbsp;-&nbsp; by @bitxeno [<samp>(e2cf2)</samp>](https://github.com/bitxeno/atvloadly/commit/e2cf2e3)
  - Replace port dialog with service settings page &nbsp;-&nbsp; by @bitxeno [<samp>(d330f)</samp>](https://github.com/bitxeno/atvloadly/commit/d330fda)
  - **device**: Resolve pairing files under %APPDATA% on Windows &nbsp;-&nbsp; by @bitxeno in https://github.com/bitxeno/atvloadly/issues/237...
  - **deps**: Move vendored go-pkcs12 from third_party to pkg &nbsp;-&nbsp; by @bitxeno [<samp>(f9a5c)</samp>](https://github.com/bitxeno/atvloadly/commit/f9a5cf8)


## 0.8.0-1

- Sync upstream image [ghcr.io/bitxeno/atvloadly:v0.8.0](https://github.com/bitxeno/atvloadly/pkgs/container/atvloadly).
- Upstream project: [bitxeno/atvloadly](https://github.com/bitxeno/atvloadly).
- Upstream release: [v0.8.0 - tvOS 17.4+](https://github.com/bitxeno/atvloadly/releases/tag/v0.8.0).
- Upstream changelog summary:
  - **desktop**: Add a native desktop app for macOS and Windows &nbsp;-&nbsp; by @bitxeno in https://github.com/bitxeno/atvloadly/issues/233...
  - **device**: Add add-device flow with manual-IP pairing and Tailscale support &nbsp;-&nbsp; by @bitxeno in https://github.com/bitxeno/atvloadly/issues/232...
  - **desktop**: Copy the locales before mygo build starts &nbsp;-&nbsp; by @bitxeno [<samp>(b1162)</samp>](https://github.com/bitxeno/atvloadly/commit/b11623d)
  - **device**: Fail fast when a manual device is unreachable &nbsp;-&nbsp; by @bitxeno [<samp>(f6c53)</samp>](https://github.com/bitxeno/atvloadly/commit/f6c53de)
  - **release**: Pass -R to gh in the publish job &nbsp;-&nbsp; by @bitxeno [<samp>(d4b4d)</samp>](https://github.com/bitxeno/atvloadly/commit/d4b4d45)
  - **[@Hintay](https://github.com/Hintay)** ([#228](https://github.com/bitxeno/atvloadly/pull/228)) — the macOS-native approach that shaped the desktop app.


## 0.7.4-1

- Sync upstream image [ghcr.io/bitxeno/atvloadly:v0.7.4](https://github.com/bitxeno/atvloadly/pkgs/container/atvloadly).
- Upstream project: [bitxeno/atvloadly](https://github.com/bitxeno/atvloadly).
- Upstream release: [v0.7.4 - tvOS 17.4+](https://github.com/bitxeno/atvloadly/releases/tag/v0.7.4).
- Upstream changelog summary:
  - > [!WARNING]
  - > The new version forces the use of a remote anisette server; refresh and install may fail due to instability of the remote anisette server, so please try again later.
  - > 新版本强制使用远程anisette服务器；由于远程anisette服务器不稳定，刷新和安装可能会失败，请稍后再试。
  - **settings**: Add anisette server configuration &nbsp;-&nbsp; by @bitxeno [<samp>(938c8)</samp>](https://github.com/bitxeno/atvloadly/commit/938c837)
  - **login**:
  - Replace the 2FA warning with a help dropdown &nbsp;-&nbsp; by @bitxeno [<samp>(3c544)</samp>](https://github.com/bitxeno/atvloadly/commit/3c54498)


## 0.7.3-1

- Sync upstream image [ghcr.io/bitxeno/atvloadly:v0.7.3](https://github.com/bitxeno/atvloadly/pkgs/container/atvloadly).
- Upstream project: [bitxeno/atvloadly](https://github.com/bitxeno/atvloadly).
- Upstream release: [v0.7.3 - tvOS 17.4+](https://github.com/bitxeno/atvloadly/releases/tag/v0.7.3).
- Upstream changelog summary:
  - **login**: Warn that 2FA needs a trusted device &nbsp;-&nbsp; by @bitxeno [<samp>(b261a)</samp>](https://github.com/bitxeno/atvloadly/commit/b261a3e)
  - **docker**:
  - Bump plumesign to v2.7.1-patch.3 to fix the SRP login 503 error &nbsp;-&nbsp; by @bitxeno [<samp>(ca8f6)</samp>](https://github.com/bitxeno/atvloadly/commit/ca8f66f)
  - **log**:
  - Rotate the app log at 10 MB and compress backups &nbsp;-&nbsp; by @bitxeno [<samp>(97826)</samp>](https://github.com/bitxeno/atvloadly/commit/97826fe)
  - **pair**:


## 0.7.2-1

- Sync upstream image [ghcr.io/bitxeno/atvloadly:v0.7.2](https://github.com/bitxeno/atvloadly/pkgs/container/atvloadly).
- Upstream project: [bitxeno/atvloadly](https://github.com/bitxeno/atvloadly).
- Upstream tag: [v0.7.2](https://github.com/bitxeno/atvloadly/tree/v0.7.2).


## 0.7.1-1

- Sync upstream image [ghcr.io/bitxeno/atvloadly:v0.7.1](https://github.com/bitxeno/atvloadly/pkgs/container/atvloadly).
- Upstream project: [bitxeno/atvloadly](https://github.com/bitxeno/atvloadly).
- Upstream release: [v0.7.1 - tvOS 17.4+](https://github.com/bitxeno/atvloadly/releases/tag/v0.7.1).
- Upstream changelog summary:
  - **login**: Recognize every plumesign 2FA prompt &nbsp;-&nbsp; by @bitxeno [<samp>(29142)</samp>](https://github.com/bitxeno/atvloadly/commit/2914219)


## 0.6.4-1

- Sync upstream image [ghcr.io/bitxeno/atvloadly:v0.6.4](https://github.com/bitxeno/atvloadly/pkgs/container/atvloadly).
- Upstream project: [bitxeno/atvloadly](https://github.com/bitxeno/atvloadly).
- Upstream release: [v0.6.4 - tvOS 17.4+](https://github.com/bitxeno/atvloadly/releases/tag/v0.6.4).
- Upstream changelog summary:
  - **install**: Support custom bundle identifier in Apple ID mode &nbsp;-&nbsp; by @bitxeno in https://github.com/bitxeno/atvloadly/issues/209...
  - **docker**:
  - Bump plumesign to v2.2.3-patch.10 &nbsp;-&nbsp; by @bitxeno [<samp>(fc776)</samp>](https://github.com/bitxeno/atvloadly/commit/fc77686)
  - **home**:
  - Keep the warning badge tooltip inside phone viewports &nbsp;-&nbsp; by @bitxeno [<samp>(7d762)</samp>](https://github.com/bitxeno/atvloadly/commit/7d76253)
  - Show the source line below the refresh date &nbsp;-&nbsp; by @bitxeno [<samp>(ce18d)</samp>](https://github.com/bitxeno/atvloadly/commit/ce18d4d)


## 0.6.3-1

- Sync upstream image [ghcr.io/bitxeno/atvloadly:v0.6.3](https://github.com/bitxeno/atvloadly/pkgs/container/atvloadly).
- Upstream project: [bitxeno/atvloadly](https://github.com/bitxeno/atvloadly).
- Upstream release: [v0.6.3 - tvOS 17.4+](https://github.com/bitxeno/atvloadly/releases/tag/v0.6.3).
- Upstream changelog summary:
  - **certificate**:
  - Import SideStore P12 exports &nbsp;-&nbsp; by @bitxeno in https://github.com/bitxeno/atvloadly/issues/198...
  - **discovery**:
  - Redact remote pairing auth tags from logs &nbsp;-&nbsp; by @YellowNest in https://github.com/bitxeno/atvloadly/issues/205...
  - **home**:
  - Wrap long source URLs inside the badge tooltip &nbsp;-&nbsp; by @bitxeno [<samp>(c3181)</samp>](https://github.com/bitxeno/atvloadly/commit/c3181e8)


## 0.6.2-1

- Sync upstream image [ghcr.io/bitxeno/atvloadly:v0.6.2](https://github.com/bitxeno/atvloadly/pkgs/container/atvloadly).
- Upstream project: [bitxeno/atvloadly](https://github.com/bitxeno/atvloadly).
- Upstream release: [v0.6.2 - tvOS 17.4+](https://github.com/bitxeno/atvloadly/releases/tag/v0.6.2).
- Upstream changelog summary:
  - **install**:
  - Isolate Apple ID staging directories &nbsp;-&nbsp; by @YellowNest in https://github.com/bitxeno/atvloadly/issues/192...
  - **notify**:
  - Return the Telegram client error instead of panicking &nbsp;-&nbsp; by @NotAFlightRisk in https://github.com/bitxeno/atvloadly/issues/194...
  - **web**:
  - Prevent deleting apps during install &nbsp;-&nbsp; by @YellowNest in https://github.com/bitxeno/atvloadly/issues/191...


## 0.6.1-1

- Sync upstream image [ghcr.io/bitxeno/atvloadly:v0.6.1](https://github.com/bitxeno/atvloadly/pkgs/container/atvloadly).
- Upstream project: [bitxeno/atvloadly](https://github.com/bitxeno/atvloadly).
- Upstream release: [v0.6.1 - tvOS 17.4+](https://github.com/bitxeno/atvloadly/releases/tag/v0.6.1).
- Upstream changelog summary:
  - **home**: Add reinstall action running the full install flow &nbsp;-&nbsp; by @bitxeno in https://github.com/bitxeno/atvloadly/issues/188...
  - **i18n**: Add Serbian localization &nbsp;-&nbsp; by @YellowNest in https://github.com/bitxeno/atvloadly/issues/190...
  - **device**: Only discover devices on private LAN addresses &nbsp;-&nbsp; by @bitxeno in https://github.com/bitxeno/atvloadly/issues/187...
  - **install**: Open a fresh socket for each submission &nbsp;-&nbsp; by @thedavidweng in https://github.com/bitxeno/atvloadly/issues/184...
  - **ipa**: Cache asset catalogs in temporary files &nbsp;-&nbsp; by @thedavidweng in https://github.com/bitxeno/atvloadly/issues/182...
  - **source**: Support private GitHub release assets &nbsp;-&nbsp; by @YellowNest in https://github.com/bitxeno/atvloadly/issues/186...


## 0.6.0-1

- Sync upstream image [ghcr.io/bitxeno/atvloadly:v0.6.0](https://github.com/bitxeno/atvloadly/pkgs/container/atvloadly).
- Upstream project: [bitxeno/atvloadly](https://github.com/bitxeno/atvloadly).
- Upstream release: [v0.6.0 - tvOS 17.4+](https://github.com/bitxeno/atvloadly/releases/tag/v0.6.0).
- Upstream changelog summary:
  - **signing**: Sign and install apps with an imported certificate (P12) &nbsp;-&nbsp; by @docloulou in https://github.com/bitxeno/atvloadly/issues/161...
  - **source**: Track GitHub releases and AltStore sources for app updates &nbsp;-&nbsp; by @docloulou and **Claude Opus 5.5** in https://github.com/bitxeno/atvloadly/issues/160...
  - **settings**: Add GitHub token settings &nbsp;-&nbsp; by @bitxeno in https://github.com/bitxeno/atvloadly/issues/174...
  - **db**:
  - Sync device fields when reinstalling existing app &nbsp;-&nbsp; by @bitxeno [<samp>(5911d)</samp>](https://github.com/bitxeno/atvloadly/commit/5911db9)
  - **device**:


## 0.5.0-1

- Sync upstream image [ghcr.io/bitxeno/atvloadly:v0.5.0](https://github.com/bitxeno/atvloadly/pkgs/container/atvloadly).
- Upstream project: [bitxeno/atvloadly](https://github.com/bitxeno/atvloadly).
- Upstream release: [v0.5.0 - tvOS 17.4+](https://github.com/bitxeno/atvloadly/releases/tag/v0.5.0).
- Upstream changelog summary:
  - **i18n**:
  - Add Swedish localization &nbsp;-&nbsp; by @YellowNest in https://github.com/bitxeno/atvloadly/issues/134 [<samp>(a3bca)</samp>](https://github.com/bitxeno/atvloadly/commit/a3bcae7)
  - **ui**:
  - Redesign frontend interface &nbsp;-&nbsp; by @YellowNest [<samp>(0d151)</samp>](https://github.com/bitxeno/atvloadly/commit/0d1518a)
  - Add persistent theme preference &nbsp;-&nbsp; by @YellowNest in https://github.com/bitxeno/atvloadly/issues/136...
  - Translate status labels and improve expiry colors &nbsp;-&nbsp; by @YellowNest in https://github.com/bitxeno/atvloadly/issues/146...


## 0.4.10-1

- Sync upstream image [ghcr.io/bitxeno/atvloadly:v0.4.10](https://github.com/bitxeno/atvloadly/pkgs/container/atvloadly).
- Upstream project: [bitxeno/atvloadly](https://github.com/bitxeno/atvloadly).
- Upstream release: [v0.4.10 - tvOS 17.4+](https://github.com/bitxeno/atvloadly/releases/tag/v0.4.10).
- Upstream changelog summary:
  - Bump Impactor version to fix GSA 503 &nbsp;-&nbsp; by @bitxeno in https://github.com/bitxeno/atvloadly/issues/131...


## 0.4.8-1

- Sync upstream image [ghcr.io/bitxeno/atvloadly:v0.4.8](https://github.com/bitxeno/atvloadly/pkgs/container/atvloadly).
- Upstream project: [bitxeno/atvloadly](https://github.com/bitxeno/atvloadly).
- Upstream release: [v0.4.8 - tvOS 17.4+](https://github.com/bitxeno/atvloadly/releases/tag/v0.4.8).
- Upstream changelog summary:
  - Fix memory leak &nbsp;-&nbsp; by @bitxeno in https://github.com/bitxeno/atvloadly/issues/127 [<samp>(e4251)</samp>](https://github.com/bitxeno/atvloadly/commit/e425141)
  - Reduce Assets.car icon decoding memory &nbsp;-&nbsp; by @bitxeno [<samp>(cf65f)</samp>](https://github.com/bitxeno/atvloadly/commit/cf65fee)


## 0.4.7-1

- Sync upstream image [ghcr.io/bitxeno/atvloadly:v0.4.7](https://github.com/bitxeno/atvloadly/pkgs/container/atvloadly).
- Upstream project: [bitxeno/atvloadly](https://github.com/bitxeno/atvloadly).
- Upstream release: [v0.4.7 - tvOS 17.4+](https://github.com/bitxeno/atvloadly/releases/tag/v0.4.7).
- Upstream changelog summary:
  - **install**: Support renaming the app via a custom app name &nbsp;-&nbsp; by @dgherman in https://github.com/bitxeno/atvloadly/issues/122...
  - **service**: Hide usbmuxd status from service status &nbsp;-&nbsp; by @bitxeno in https://github.com/bitxeno/atvloadly/issues/123...


## 0.4.6-1

- Sync upstream image [ghcr.io/bitxeno/atvloadly:v0.4.6](https://github.com/bitxeno/atvloadly/pkgs/container/atvloadly).
- Upstream project: [bitxeno/atvloadly](https://github.com/bitxeno/atvloadly).
- Upstream release: [v0.4.6 - tvOS 17.4+](https://github.com/bitxeno/atvloadly/releases/tag/v0.4.6).
- Upstream changelog summary:
  - **install**:
  - Support install with IPA URL &nbsp;-&nbsp; by @bitxeno [<samp>(dbb98)</samp>](https://github.com/bitxeno/atvloadly/commit/dbb9837)
  - Auto-select last-used account via IPA bundle identifier &nbsp;-&nbsp; by @bitxeno and **opencode** [<samp>(1a720)</samp>](https://github.com/bitxeno/atvloadly/commit/1a7200b)
  - **api**:
  - Add install api &nbsp;-&nbsp; by @bitxeno [<samp>(cf7fb)</samp>](https://github.com/bitxeno/atvloadly/commit/cf7fba3)
  - Show a toast notification for new app installations triggered via MCP / API &nbsp;-&nbsp; by @bitxeno [<samp>(3bd0d)</samp>](https://github.com/bitxeno/atvloadly/commit/3bd0d88)


## 0.4.5-1

- Sync upstream image [ghcr.io/bitxeno/atvloadly:v0.4.5](https://github.com/bitxeno/atvloadly/pkgs/container/atvloadly).
- Upstream project: [bitxeno/atvloadly](https://github.com/bitxeno/atvloadly).
- Upstream release: [v0.4.5 - tvOS 17.4+](https://github.com/bitxeno/atvloadly/releases/tag/v0.4.5).
- Upstream changelog summary:
  - **pair**: Preserve leading zeros in PIN input &nbsp;-&nbsp; by @rounder-moss in https://github.com/bitxeno/atvloadly/issues/114...


## 0.4.4-1

- Sync upstream image to v0.4.4.


## 0.4.3-1

- Sync upstream image to v0.4.3.


## 0.4.2-1

- Initial Home Assistant add-on wrapper for `ghcr.io/bitxeno/atvloadly:v0.4.2`.
