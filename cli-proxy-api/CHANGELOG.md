# Changelog

## 8.2.0-1

- Sync upstream image [eceasy/cli-proxy-api:v8.2.0](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.2.0](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.2.0).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - refactor(management)!: retire built-in v0 management endpoints (ac8a167c0)
  - Merge pull request #9463 from router-for-me/api (e60c856f3)
  - chore: update AGENTS.md (96d7d7bb7)

## 8.1.43-1

- Sync upstream image [eceasy/cli-proxy-api:v8.1.43](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.1.43](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.1.43).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - feat(auth): share OAuth reauthorization logic through the SDK (afbee6fe3)
  - Merge pull request #9454 from router-for-me/auth (c4aacbfdb)
  - feat(auth): share OAuth reauthorization logic through the SDK by @hkfires in https://github.com/router-for-me/CLIProxyAPI/pull/9454

## 8.1.41-1

- Sync upstream image [eceasy/cli-proxy-api:v8.1.41](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.1.41](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.1.41).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(interactions): emit function_call.id and synthesize paired call_id for Gemini requests (cd7b7500b)
  - Merge pull request #9397 from sususu98/fix/gemini-interactions-function-call-id-9396 (faf2aadf6)
  - fix(interactions): preserve explicit tool ID pairing in mixed-ID Gemini waves (e464365cf)

## 8.1.40-1

- Sync upstream image [eceasy/cli-proxy-api:v8.1.40](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.1.40](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.1.40).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(auth): align pool cooldown reset fields with earliest recovery (a0d7e29db)
  - fix(vertex): sanitize wrapped AI Studio thought signatures on Google Vertex hosts (4a4c4c70c)
  - fix(codex): normalize inline input_audio to audio_url for OpenAI API hosts (feeed5ea6)

## 8.1.39-1

- Sync upstream image [eceasy/cli-proxy-api:v8.1.39](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.1.39](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.1.39).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(auth): back off proportionally when proactive refreshes cannot extend token expiry (91168178b)
  - perf(translator): cache Antigravity stream tool-name maps once per stream (187a335d3)
  - fix(responses): close stale WS session and keep plugin prewarm local on HTTP fallback (cee201df9)

## 8.1.38-1

- Sync upstream image [eceasy/cli-proxy-api:v8.1.38](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.1.38](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.1.38).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(responses): preserve anthropic refusal details in streams (fff94cf33)
  - fix(api,client): forward caller_scope metadata on direct auth selection routes (102632748)
  - fix(translator,util): preserve functionDeclarations casing and lowercase Protobuf schema types (f0e334a41)

## 8.1.37-1

- Sync upstream image [eceasy/cli-proxy-api:v8.1.37](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.1.37](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.1.37).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - docs(readme): add CPA Deck to the community projects list (255507fde)
  - feat(devin): discover model limits and capabilities in the catalog fetcher (3802d4961)
  - docs(readme): clarify CPA Deck use cases and native integrations (b1ce7d0eb)

## 8.1.36-1

- Sync upstream image [eceasy/cli-proxy-api:v8.1.36](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.1.36](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.1.36).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(logging): render request and response headers in deterministic key order (57ce2a168)
  - perf(codex): avoid unnecessary original payload snapshots for unmatched rules (5e7e63c37)
  - perf(codex): stream Responses ojson.Doc request bodies without full serialization (f8b89971b)

## 8.1.35-1

- Sync upstream image [eceasy/cli-proxy-api:v8.1.35](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.1.35](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.1.35).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - perf(codex): reuse canonical websocket frame and avoid re-framing on write retry (a5624fe75)
  - perf(session): avoid request-sized allocations when deriving session IDs (1d02cfde0)
  - perf(auth): avoid full payload copies in Antigravity request classification (f7286dbea)

## 8.1.34-1

- Sync upstream image [eceasy/cli-proxy-api:v8.1.34](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.1.34](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.1.34).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - perf(translator): skip inactive plugin hooks across translation pipeline (9ba759c9d)
  - perf(codex): release request buffers during responses streaming (b50ad772f)
  - fix(openai): prevent post-done tool argument deltas on early finish_reason (d65cad05e)

## 8.1.32-1

- Sync upstream image [eceasy/cli-proxy-api:v8.1.32](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.1.32](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.1.32).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(images): select image protocol per provider for shared models (7182d7a0b)
  - fix(antigravity): reject stale Claude tool replay identity (#9131) (af7123d2f)
  - fix(interactions): translate Gemini toolConfig.functionCallingConfig and Interactions ToolChoiceConfig (#9147) (91ea857ef)

## 8.1.31-1

- Sync upstream image [eceasy/cli-proxy-api:v8.1.31](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.1.31](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.1.31).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(plugins): stabilize Windows native ABI v2 bridge (4bcc50d0f)
  - **Full Changelog**: https://github.com/router-for-me/CLIProxyAPI/compare/v8.1.30...v8.1.31

## 8.1.29-1

- Sync upstream image [eceasy/cli-proxy-api:v8.1.29](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.1.29](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.1.29).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - feat(codex): support opt-in MP4 uploads and server-side video reads for Responses (d07379abc)
  - fix(codex): stop video replay even when a continue rule matches (4d69fd02c)
  - fix(codex): let caller cancellation govern upload finalization (2e4afffeb)

## 8.1.27-1

- Sync upstream image [eceasy/cli-proxy-api:v8.1.27](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.1.27](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.1.27).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - feat(sdk): expose shared credential and probe helpers (4c365e1bd)
  - Merge pull request #9089 from router-for-me/sdk (466d4c96b)
  - feat(sdk): expose shared credential and probe helpers by @hkfires in https://github.com/router-for-me/CLIProxyAPI/pull/9089

## 8.1.24-1

- Sync upstream image [eceasy/cli-proxy-api:v8.1.24](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.1.24](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.1.24).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(meta): preserve successful usage after websocket closure (b1230f96e)
  - fix(codex): omit audio input modality from embedded gpt-5.5 baseline catalog entry (762ad7c36)
  - fix(translator): reject unsupported video_url parts in chat to codex requests (19e651fa5)

## 8.1.23-1

- Sync upstream image [eceasy/cli-proxy-api:v8.1.23](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.1.23](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.1.23).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - feat(vertex): support per-model context length overrides (4cadbf1e4)
  - feat(codex): add persistent and ultra mode support (d059100f2)
  - Merge pull request #9023 from router-for-me/codex-persistent (84bb67335)

## 8.1.21-1

- Sync upstream image [eceasy/cli-proxy-api:v8.1.21](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.1.21](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.1.21).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - feat(meta): add HTTP/1.1 transport and provider-wide connection pool (#8975) (d8981c87e)
  - fix(meta): default idle-conn-timeout to 60s below edge 70s close (3816fc97d)
  - Merge pull request #8976 from sususu98/fix/meta-default-idle-timeout-60s (7e21aa1f3)

## 8.1.20-1

- Sync upstream image [eceasy/cli-proxy-api:v8.1.20](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.1.20](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.1.20).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(auth): scope signed-history replay guard to Antigravity attempts (2d4b635df)
  - fix(antigravity): inherit static web search for thinking variants (a5f818fb6)
  - feat(auth): add Google AI Ultra OAuth login flow (8aaf875c8)

## 8.1.19-1

- Sync upstream image [eceasy/cli-proxy-api:v8.1.19](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.1.19](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.1.19).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(examples): restore buildable go.sum for claude-web-search-router plugin (76804cecd)
  - fix(examples): restore web search router build after rebase (5e9704539)
  - fix(codex): preserve active websocket turn attempt context on Home stream error invalidation (50c994ce1)

## 8.1.18-1

- Sync upstream image [eceasy/cli-proxy-api:v8.1.18](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.1.18](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.1.18).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(claude): emit empty tools array for cloaked sdk-cli requests (4264d35a8)
  - fix(interactions): hoist leading system/developer responses items and scope Devin sanitizer (012b0eb04)
  - fix(translator): handle codex message phase and separate visible messages (93ee0b484)

## 8.1.17-1

- Sync upstream image [eceasy/cli-proxy-api:v8.1.17](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.1.17](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.1.17).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(translator): extract multimodal Interactions function_result media into functionResponse.parts (032fa3857)
  - fix(auth): fix TOS refresh disablement, lock ordering, and bulk refresh status filter (5aafdb448)
  - fix(claude): align x-claude-code header casing, order, and tool-provenance beta slot (53e6d28df)

## 8.1.15-1

- Sync upstream image [eceasy/cli-proxy-api:v8.1.15](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.1.15](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.1.15).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(handlers,pluginhost,auth): reconcile post-terminal SSE/WS delivery for plugin streams (36a31363c)
  - fix(openai,pluginhost,helps): harden WS disconnect race, error-chunk delivery release, and terminal scan (684bf158f)
  - fix(auth): buffer fragmented terminal SSE lines across stream chunks (8d9ee55a2)

## 8.1.14-1

- Sync upstream image [eceasy/cli-proxy-api:v8.1.14](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.1.14](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.1.14).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(auth): ensure persisted plugin OAuth credentials use .json filenames (88afd712a)
  - fix(claude): forward anthropic-ratelimit headers on 429 errors (1256eef2e)
  - Merge pull request #8730 from router-for-me/codex/fix-windows-go-tests (d29210681)

## 8.1.12-1

- Sync upstream image [eceasy/cli-proxy-api:v8.1.12](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.1.12](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.1.12).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(antigravity): scrub expired thought signatures after CountTokens reasoning replay (6164b6c1)
  - fix(antigravity): map numeric thinkingLevel 100 to xhigh (a643ba2a)
  - fix(antigravity): route v1internal-only thinkingLevel requests via CCPA instead of v1alpha (d149c75e)


## 8.1.8-1

- Sync upstream image [eceasy/cli-proxy-api:v8.1.8](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.1.8](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.1.8).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - test(auth): run session cache TTL refresh checks on virtual time (e1e87409)
  - fix(registry): isolate empty model header overrides (402d4586)
  - fix(codex): fail over in-stream billing quota errors during bootstrap buffering (b2e33162)


## 8.1.7-1

- Sync upstream image [eceasy/cli-proxy-api:v8.1.7](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.1.7](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.1.7).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - test(pluginhost): align unix plugin reload test with fresh-image contract (830b9cac)
  - fix(gemini): place merged follow-up user parts before function responses (7fa52365)
  - fix(pluginhost): preserve scheduler routing across reconfigure, hot reload, and dir errors (47f18e4d)


## 8.1.6-1

- Sync upstream image [eceasy/cli-proxy-api:v8.1.6](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.1.6](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.1.6).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(codex): renew websocket read deadline on active heartbeats and new turns (46c3467a)
  - feat(home): add local plugin executor dispatch (6acc778c)
  - Merge pull request #8515 from router-for-me/acp (0aaf6d1c)


## 8.1.3-1

- Sync upstream image [eceasy/cli-proxy-api:v8.1.3](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.1.3](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.1.3).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(claude): stabilize advisor system prompt placement (f73b8132)
  - fix(translator): preserve Claude generation constraints (32842348)
  - fix(translator,executor): harden Claude generation constraints and Vertex max output token cap (ac415c08)


## 8.1.2-1

- Sync upstream image [eceasy/cli-proxy-api:v8.1.2](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.1.2](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.1.2).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(copilot): flatten cross-protocol assistant text and record upstream API logs (f911b453)
  - fix(copilot): flatten native assistant text history (9abeef8c)
  - Merge pull request #7926 from router-for-me/copilot (657ffc19)


## 8.1.1-1

- Sync upstream image [eceasy/cli-proxy-api:v8.1.1](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.1.1](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.1.1).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(util): guard const, enum, and additionalProperties schema passes with isPropertyDefinition (cad3ae5d)
  - fix(util): normalize tuple and non-object array items for native Gemini schemas (c9e6e2e3)
  - fix(xai): evict ephemeral and 24h idle websocket ID states (679166b8)


## 8.1.0-1

- Sync upstream image [eceasy/cli-proxy-api:v8.1.0](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.1.0](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.1.0).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - feat(copilot): add GitHub Copilot provider support (7ae771fc)
  - feat(copilot): support OAuth model aliases and exact route-aware selection (5dff8b67)
  - fix(codex): sync temp file before close and rename in WriteJSONFileAtomic (6d703fdf)


## 8.0.80-1

- Sync upstream image [eceasy/cli-proxy-api:v8.0.80](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.0.80](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.0.80).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(auth): honor stop rules and retry limits in antigravity credits fallback (a35e8be3)
  - fix(claude): strip foreign advisor blocks after credential rebind (91a3f455)
  - feat(plugin): support credential-scoped after-auth request termination (5bfae629)


## 8.0.79-1

- Sync upstream image [eceasy/cli-proxy-api:v8.0.79](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.0.79](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.0.79).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(antigravity): update Hub changelists to 2.33.0 and pin unmapped versions (f2b00303)
  - feat(home): enable home-backed codex continuity (edab7750)
  - Merge pull request #7693 from router-for-me/home (eff9e4c3)


## 8.0.78-1

- Sync upstream image [eceasy/cli-proxy-api:v8.0.78](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.0.78](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.0.78).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(claude): defer OAuth token refresh during macOS maintenance wakes (5002fe72)
  - fix(translator): preserve non-string type schemas when converting Gemini tools to Claude (9b4f3f30)
  - fix(translator): preserve complete interactions calls in gemini streams (65864c04)


## 8.0.77-1

- Sync upstream image [eceasy/cli-proxy-api:v8.0.77](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.0.77](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.0.77).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - feat(payload): add regex support to payload replace rules (cc1d5d78)
  - feat(payload): extend replace to system and developer roles (25501b6b)
  - fix(logging): separate local errors from upstream responses (1c0ec3ce)


## 8.0.76-1

- Sync upstream image [eceasy/cli-proxy-api:v8.0.76](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.0.76](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.0.76).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(clienterror,openai): classify bio_policy and safety policy blocks as 400 request faults (1f76e479)
  - fix(codex): preserve string errors and recognize untyped failures (20df0c25)
  - fix(openai,codex): build stream errors via ojson.Doc and preserve SSE status (80e8350c)


## 8.0.75-1

- Sync upstream image [eceasy/cli-proxy-api:v8.0.75](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.0.75](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.0.75).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - feat(payload): add user text replacement payload rules (f00a3d39)
  - perf(executor): optimize payload user text replacement (5aa44948)
  - fix(config): preserve empty payload replacements on save (ecae1a4f)


## 8.0.72-1

- Sync upstream image [eceasy/cli-proxy-api:v8.0.72](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.0.72](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.0.72).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(antigravity): disable pool-wide TOS pause by default (e96d4c48)
  - **Full Changelog**: https://github.com/router-for-me/CLIProxyAPI/compare/v8.0.71...v8.0.72


## 8.0.69-1

- Sync upstream image [eceasy/cli-proxy-api:v8.0.69](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.0.69](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.0.69).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - feat(api): add opt-in server.shutdown-timeout for graceful request draining (73b86c7f)
  - docs(readme): add OriginCoder provider listing to English and Japanese READMEs (f7ae8fee)
  - **Full Changelog**: https://github.com/router-for-me/CLIProxyAPI/compare/v8.0.68...v8.0.69


## 8.0.67-1

- Sync upstream image [eceasy/cli-proxy-api:v8.0.67](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.0.67](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.0.67).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(auth): preserve large weighted pool fairness and force cooldowns (9d7d012b)
  - docs(README): add AICodeMirror sponsor banner to EN, CN, and JA readmes (8bba7a77)
  - **Full Changelog**: https://github.com/router-for-me/CLIProxyAPI/compare/v8.0.66...v8.0.67


## 8.0.63-1

- Sync upstream image [eceasy/cli-proxy-api:v8.0.63](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.0.63](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.0.63).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - feat(cmd): add -login-proxy flag for CLI OAuth logins (bebd92c4)
  - fix(devin): count cache-write tokens in total input (eb6e25ab)
  - fix(watcher): update active auth directory and fsnotify watch on runtime auth-dir changes (628e54ab)


## 8.0.61-1

- Sync upstream image [eceasy/cli-proxy-api:v8.0.61](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.0.61](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.0.61).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - docs(readme): mention cpa-status in Hermes entry (418b824c)
  - docs(readme): add SWE-2 Flash to Devin models (59a2b353)
  - fix(codex): preserve SIWC rotations and honor renewal windows (80ee739f)


## 8.0.60-1

- Sync upstream image [eceasy/cli-proxy-api:v8.0.60](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.0.60](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.0.60).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(auth): keep native Codex available during SIWC recovery (5f38d557)
  - Merge pull request #7305 from router-for-me/fix/codex-refresh-uncertain-outcome (bbefed68)
  - fix(openai): replace responses websocket transcript when pending tool calls are unanswered (f4d3f061)


## 8.0.59-1

- Sync upstream image [eceasy/cli-proxy-api:v8.0.59](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.0.59](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.0.59).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(codex): prevent replay after uncertain refresh outcomes (68cd7572)
  - feat(management): expose oauth_provider in credential list (0559fa3c)
  - fix(codex): normalize small output budgets for all source formats (bfac8586)


## 8.0.57-1

- Sync upstream image [eceasy/cli-proxy-api:v8.0.57](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.0.57](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.0.57).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(usage): clear consumed queue slot in usage manager dispatcher (f2e255f7)
  - fix(codex): handle Responses-Lite hosted image_generation compatibility (8fb60326)
  - feat(devin): update devin_models.json with swe-2-flash, nemotron-3-5-super, and gpt-6-1-terra (a3c84a37)


## 8.0.56-1

- Sync upstream image [eceasy/cli-proxy-api:v8.0.56](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.0.56](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.0.56).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(logging,clienterror): classify mid-stream cyber blocks as 400 and persist error logs (c3938b72)
  - fix(logging,executor): preserve Claude Fast classified error status and cap deferred body buffering (0a94b2ae)
  - perf,fix(logging,websocket): avoid 200 OK body buffering and synchronize ws disconnect error logging (69a032de)


## 8.0.53-1

- Sync upstream image [eceasy/cli-proxy-api:v8.0.53](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.0.53](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.0.53).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(auth): prevent auto-refresh spin for disabled credentials with rejected refresh tokens (e5827065)
  - fix(claude): keep Fable-only 429 rejections model-scoped when 5h headers are omitted (0130d6f3)
  - fix(devin): sanitize embedded exec tool phrases and stop retrying request-caused 403 errors (e25b7daf)


## 8.0.52-1

- Sync upstream image [eceasy/cli-proxy-api:v8.0.52](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.0.52](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.0.52).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(auth/antigravity): request aicode OAuth scope (7c627ffb)
  - fix(helps): release TransportCache mutex on builder panic and retire purged entries (8a82bed5)
  - fix(pluginhost): scope model execution streams to the owning plugin and instance (3698b159)


## 8.0.51-1

- Sync upstream image [eceasy/cli-proxy-api:v8.0.51](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.0.51](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.0.51).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - chore(meta): match Muse Code 1.4.14 client headers (d9a688e6)
  - fix(meta): include Muse namespace in tool-bearing requests (b147b8d2)
  - fix(xai): support Grok Imagine Video 1.5 Lite (f0ddc38f)


## 8.0.49-1

- Sync upstream image [eceasy/cli-proxy-api:v8.0.49](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.0.49](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.0.49).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - feat(claude): add opt-in visible Codex commentary with preserved replay (cc4b9949)
  - fix(gemini): strip empty part objects from systemInstruction (#7136) (4c46f0aa)
  - feat(pluginhost): allow plugins to register multiple OAuth login entries (a8dbebab)


## 8.0.48-1

- Sync upstream image [eceasy/cli-proxy-api:v8.0.48](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.0.48](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.0.48).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - test(openai): assert websocket disconnect error event (fa42f390)
  - fix(devin): classify JSON control character errors (02ee3139)
  - Merge pull request #7092 from sususu98/fix/slow-test-disconnect (56efc81f)


## 8.0.47-1

- Sync upstream image [eceasy/cli-proxy-api:v8.0.47](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.0.47](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.0.47).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - perf(pluginhost): allow frontend auth providers to opt out of request body delivery (e324e481)
  - feat(pluginhost): support raw request body byte-range patching (0fe38224)
  - docs(readme): add Nia Live Demo to "Who is with us?" (535110e1)


## 8.0.45-1

- Sync upstream image [eceasy/cli-proxy-api:v8.0.45](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.0.45](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.0.45).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - perf(thinking): skip document copies when deleting absent fields (6b56ce6c)
  - fix(signature): recognize Vertex bare-Tink Gemini thought signatures (58a4d04f)
  - fix(signature): scope Vertex bare-Tink replay to Vertex targets (1398f273)


## 8.0.44-1

- Sync upstream image [eceasy/cli-proxy-api:v8.0.44](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.0.44](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.0.44).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(handlers): report cancellation when stream closes before first chunk (712e4970)
  - fix(auth,pluginapi,usage): share per-selection ID between Scheduler.Pick and UsageRecord (e5321f53)
  - feat(codex): add full-chain compression for Codex upstream and downstream traffic (064e008b)


## 8.0.43-1

- Sync upstream image [eceasy/cli-proxy-api:v8.0.43](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.0.43](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.0.43).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(lint): resolve go vet lostcancel and static analysis warnings from v8.0.42 (2bb6ac6f)
  - fix(codex): bind duplex websocket turns to requested client model after interceptor rewrites (6340fe43)
  - fix(openai): isolate duplex turn reauthorization from gin context and enforce bound principal (3e7a21e2)


## 8.0.42-1

- Sync upstream image [eceasy/cli-proxy-api:v8.0.42](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.0.42](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.0.42).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(store,home): handle repository index and packfile corruption and wrap Redis connections with cancelable dialer (0d3ca1d3)
  - fix(kimi): share thinking replay across K3.1 Pro variants (ab139b45)
  - fix(antigravity): restore non-stream tool signatures and preserve stream call indices (da21f1e5)


## 8.0.41-1

- Sync upstream image [eceasy/cli-proxy-api:v8.0.41](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.0.41](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.0.41).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - feat(home): add cluster latency telemetry and probing (e45f9426)
  - Merge pull request #6903 from router-for-me/home (41a4b9f4)
  - fix(codex): map commentary phase messages to thinking blocks in Claude response translator (376015c3)


## 8.0.40-1

- Sync upstream image [eceasy/cli-proxy-api:v8.0.40](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.0.40](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.0.40).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(usage): propagate claude usage.speed into response service tier (b90190db)
  - test(pluginhost,handlers): fix flaky races in plugin load and stream cancel tests (a014ba0e)
  - fix(pluginhost): pass decoded request body to frontend auth plugins (13874f1f)


## 8.0.38-1

- Sync upstream image [eceasy/cli-proxy-api:v8.0.38](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.0.38](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.0.38).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - feat(home): add planned cluster rebalance handoff (befcba23)
  - fix(codex): preserve explicit parallel_tool_calls false in OpenAI translators (99d1698f)
  - perf(claude/responses): resolve namespaces from cached state and extract request echo once (f4a2d040)


## 8.0.37-1

- Sync upstream image [eceasy/cli-proxy-api:v8.0.37](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.0.37](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.0.37).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - feat(vertex): support per-model and per-credential openapi routing settings (d44f8682)
  - feat(pluginhost): add host.auth.models callback for per-credential model lookup (4846a289)
  - feat(management): add read-only SIWC credential status endpoint (06fd5b8b)


## 8.0.35-1

- Sync upstream image [eceasy/cli-proxy-api:v8.0.35](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.0.35](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.0.35).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(util): strip readOnly and writeOnly keywords in Gemini schema cleaners (154d5144)
  - feat(cache): add Home KV support to Claude web search result cache (ab9c06b4)
  - feat(executor): support Codex remote-compaction v2 on Kimi and Meta Responses routes (344e0ef9)


## 8.0.33-1

- Sync upstream image [eceasy/cli-proxy-api:v8.0.33](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.0.33](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.0.33).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - docs(readme): add Hermes CLIProxyAPI Provider to "Who is with us?" (8071ef59)
  - Merge pull request #6684 from duu261/docs/readme-hermes-cliproxyapi-provider (cba68c25)
  - feat(claude): synthesize adaptive thinking block binding for preserved-thinking models (e13bc9a1)


## 8.0.32-1

- Sync upstream image [eceasy/cli-proxy-api:v8.0.32](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.0.32](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.0.32).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - feat(docs): add kedaya.ai as a new AI model API relay service provider in README files (e7003d2a)
  - feat(claude): clean and normalize Claude tool arguments against original schemas (202b8b8c)
  - feat(claude): add session date pin retention to preserve continuity across credential switches (7604d3df)


## 8.0.31-1

- Sync upstream image [eceasy/cli-proxy-api:v8.0.31](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.0.31](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.0.31).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - feat(claude): pin validated request body per-stream in OpenAI Responses translation (7a511e4d)
  - feat(management): add optimistic concurrency control with ETag and If-Match to v8 config endpoints (fa68946a)
  - feat(pluginhost): add content-addressed shadow copies for dynamic library loading (355fd10e)


## 8.0.29-1

- Sync upstream image [eceasy/cli-proxy-api:v8.0.29](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.0.29](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.0.29).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - feat(registry): add gemini-3.8 model variants and update test cases (a19a8ecd)
  - feat(claude): ensure unique tool use IDs across turns in Gemini response translator (58257007)
  - feat(gemini): treat MALFORMED_FUNCTION_CALL as retryable API error in Claude translation (7f2f17d7)


## 8.0.28-1

- Sync upstream image [eceasy/cli-proxy-api:v8.0.28](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.0.28](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.0.28).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - docs(readme): clarify Antigravity Claude 5.5 availability (a4a545c0)
  - docs(readme): add Haiku 5.5 and refresh Antigravity availability (02efbf13)
  - fix(claude): restore passthrough MCP tools wrapped with their full mcp__ name (02fc76b1)


## 8.0.27-1

- Sync upstream image [eceasy/cli-proxy-api:v8.0.27](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.0.27](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.0.27).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - feat(streaming): support send-keepalive-before-ft option (519d590e)
  - Merge pull request #6557 from devbymak/docs/add-sub2api (bf934162)
  - docs: add sub2api to "Who is with us?" by @devbymak in https://github.com/router-for-me/CLIProxyAPI/pull/6557


## 8.0.25-1

- Sync upstream image [eceasy/cli-proxy-api:v8.0.25](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.0.25](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.0.25).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - feat(codex): support Sign in with ChatGPT (7b0319fb)
  - fix(codex): fallback default model template when gpt-5.5 is missing (e240bd84)
  - feat(routing): support session-affinity-rebind-on option (7a687f42)


## 8.0.23-1

- Sync upstream image [eceasy/cli-proxy-api:v8.0.23](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.0.23](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.0.23).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(codex): preserve resolved upstream model in direct openai image requests (51bde0ff)
  - fix(claude): defer stream message delta emission to trailing usage chunk (9a7db8e3)
  - fix(claude): preserve mid-conversation effort directives during system insertion (2d8ec73b)


## 8.0.22-1

- Sync upstream image [eceasy/cli-proxy-api:v8.0.22](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.0.22](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.0.22).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - feat(openai): support response.interrupt in responses websocket handling (6331b38b)
  - fix(antigravity): include thoughts token count in openai completion tokens (ab151f5d)
  - fix(claude): ignore overage billing resets in unified rate limit parsing (80809679)


## 8.0.20-1

- Sync upstream image [eceasy/cli-proxy-api:v8.0.20](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.0.20](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.0.20).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(translator): stop dropping attachments and empty turns (3b69068e)
  - feat(xai): dynamically fetch latest Grok CLI version from npm registry with fallback (90654da5)
  - Merge pull request #6441 from soilSpoon/fix/attachment-parts (7cd8f7ba)


## 8.0.17-1

- Sync upstream image [eceasy/cli-proxy-api:v8.0.17](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.0.17](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.0.17).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(gemini): support camelCase systemInstruction in request translation (d510dccf)
  - fix(gemini): map refusal finish reasons and handle partless stream completion in Claude response translation (a0d31924)
  - fix(gemini): handle carrier thinking blocks for signed visible text and tool calls in Claude response translation (68ea171d)


## 8.0.16-1

- Sync upstream image [eceasy/cli-proxy-api:v8.0.16](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.0.16](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.0.16).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - docs(readme): add panel4cliproxyapi to community projects (980c3bc3)
  - docs(readme): add cliproxy-rs to More choices (6d06098d)
  - docs(readme): add Oh-My-CPA to usage statistics (dfd7c638)


## 8.0.15-1

- Sync upstream image [eceasy/cli-proxy-api:v8.0.15](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.0.15](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.0.15).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(openai): report error on truncated stream missing finish_reason (97dd9eec)
  - fix(antigravity): treat client disconnect after terminal stream chunk as success (a4acc9f7)
  - **Full Changelog**: https://github.com/router-for-me/CLIProxyAPI/compare/v8.0.14...v8.0.15


## 8.0.13-1

- Sync upstream image [eceasy/cli-proxy-api:v8.0.13](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.0.13](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.0.13).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - perf(claude): prefilter JSON payloads before diagnostic walks (5dbce4f3)
  - fix(antigravity): replace retired Claude 4.6 models with 5.5 (e3abd9ae)
  - fix(antigravity): align Claude 5.5 token limits with upstream catalog (c575291a)


## 8.0.10-1

- Sync upstream image [eceasy/cli-proxy-api:v8.0.10](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.0.10](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.0.10).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - docs(readme): refresh provider models and add Muse Code and Devin (#6118) (028f6a19)
  - fix(signature): suppress routine Gemini bypass logs (f3fd2f23)
  - refactor(signature): improve logging and sanitize logic for Gemini signatures (9f35c1dc)


## 8.0.8-1

- Sync upstream image [eceasy/cli-proxy-api:v8.0.8](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.0.8](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.0.8).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(xai): bump pinned grok client version to 1.0.44 for chat-proxy (b467a83c)
  - Merge pull request #6252 from ggbdpq/fix/xai-grok-client-version-bump (fd48ea68)
  - fix(xai): bump pinned grok client version to 1.0.44 for chat-proxy by @ggbdpq in https://github.com/router-for-me/CLIProxyAPI/pull/6252


## 8.0.4-1

- Sync upstream image [eceasy/cli-proxy-api:v8.0.4](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.0.4](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.0.4).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - feat(config): preserve unknown nested fields as comments during v8 migration (48686ccc)
  - fix(codex): normalize empty function call arguments in responses requests (5d8bb3d9)
  - fix(claude): remap MCP aliases in tool_addition/tool_removal blocks (958eeca7)


## 8.0.3-1

- Sync upstream image [eceasy/cli-proxy-api:v8.0.3](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v8.0.3](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.0.3).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(pluginhost): preserve disabled state in host auth callbacks (5756d76e)
  - feat(config): warn on unrecognized sections during v8 migration (01274e22)
  - fix(meta): strip unsupported search_content_types from web search tools (2c27e61f)


## 7.3.20-1

- Sync upstream image [eceasy/cli-proxy-api:v7.3.20](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.3.20](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.3.20).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - feat(tui): support remote management base URL for client mode (ef9e7120)
  - **Full Changelog**: https://github.com/router-for-me/CLIProxyAPI/compare/v7.3.19...v7.3.20


## 7.3.18-1

- Sync upstream image [eceasy/cli-proxy-api:v7.3.18](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.3.18](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.3.18).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(devin): ensure swe-1-6-slow is preserved as a builtin model (60325f47)
  - fix(auth): preserve attributes and path across plugin refreshes (5530cbd2)
  - fix(auth): unschedule disabled invalid_grant credentials and apply exponential backoff for enabled invalid_grant (58461c8f)


## 7.3.17-1

- Sync upstream image [eceasy/cli-proxy-api:v7.3.17](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.3.17](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.3.17).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - feat(executor): enhance sanitizeXAIResponsesBody to utilize resolved thinking support (984aee8d)
  - fix(codex): send the ChatGPT routing hint native Codex sends (b97f71da)
  - refactor(executor): remove unsupported reasoning effort handling and update related tests (6d1d74b3)


## 7.3.16-1

- Sync upstream image [eceasy/cli-proxy-api:v7.3.16](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.3.16](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.3.16).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(antigravity): sanitize Claude tool IDs and resolve collisions (580df95a)
  - feat(registry): update devin model definitions (65459cac)
  - fix(logging): prevent request log collisions and select latest log by ID (e6fcfa34)


## 7.3.15-1

- Sync upstream image [eceasy/cli-proxy-api:v7.3.15](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.3.15](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.3.15).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - Merge pull request #6049 from ZYHUO/main (1efd01dc)
  - docs(readme): add CLIProxy Quota Tray to community projects (e01806f9)
  - feat(registry): add grok-4.7-build-fast model and update grok-4.7 (fc914b9d)


## 7.3.12-1

- Sync upstream image [eceasy/cli-proxy-api:v7.3.12](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.3.12](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.3.12).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - perf(codex): avoid discarded copies of SSE data lines (cbf83183)
  - perf(codex): batch tool schema rewrites (56518489)
  - perf: index Responses tools and cache stream request validation (8a6a3968)


## 7.3.10-1

- Sync upstream image [eceasy/cli-proxy-api:v7.3.10](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.3.10](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.3.10).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - feat(translator): support builtin tools in gemini and antigravity interactions (cdfb79ef)
  - fix(claude): accept newer patch releases as native clients (#5820) (83a4913a)
  - docs(claude): clarify patch version floor rationale for native passthrough (c52ca7bd)


## 7.3.9-1

- Sync upstream image [eceasy/cli-proxy-api:v7.3.9](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.3.9](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.3.9).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(translator): deduct cache_write_tokens from input_tokens in openai/codex to claude (#5956) (883660fb)
  - Merge pull request #5962 from router-for-me/fix/issue-5956-cache-write-deduction (12773e74)
  - fix(translator): align tool choice mapping and enforce fail-closed handling (49eec664)


## 7.3.8-1

- Sync upstream image [eceasy/cli-proxy-api:v7.3.8](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.3.8](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.3.8).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - feat(xai): allow grok imagine aspect_ratio 9:20 (75bd6a60)
  - feat(xai): also allow grok imagine aspect_ratio 20:9 (f049e00b)
  - fix(claude): skip retry-after header on overage-only rejections (1cce9325)


## 7.3.7-1

- Sync upstream image [eceasy/cli-proxy-api:v7.3.7](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.3.7](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.3.7).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - feat(management): paginate auth file listings (76ac75e6)
  - Merge pull request #5897 from camy-x/feat/auth-files-pagination (46d4baff)
  - fix(devin): support images in tool results (64c9433f)


## 7.3.6-1

- Sync upstream image [eceasy/cli-proxy-api:v7.3.6](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.3.6](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.3.6).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(codex): recognize codex_exec user agent for multi-agent v2 optimization (923a8c30)
  - docs(readme): update links after GitHub username change (cfeeeb34)
  - Merge pull request #5725 from ztzpro/main (87561b67)


## 7.3.4-1

- Sync upstream image [eceasy/cli-proxy-api:v7.3.4](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.3.4](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.3.4).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - feat(meta): add native Meta (Muse Code) provider and OAuth device flow (54d4f4c0)
  - fix(cli): make config optional in commandMode so login works without existing config.yaml (fbf74645)
  - feat(meta): mint LLM API key from device access token via /muse-code/key (30191c3a)


## 7.3.3-1

- Sync upstream image [eceasy/cli-proxy-api:v7.3.3](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.3.3](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.3.3).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(codex): buffer keepalive and empty item announcements during codex bootstrap (cb73cd99)
  - feat(devin): support port-free manual code login in no-browser mode (fe2fdde8)
  - fix(devin): align OAuth authorization URL parameter order with official CLI binary (09807c57)


## 7.3.2-1

- Sync upstream image [eceasy/cli-proxy-api:v7.3.2](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.3.2](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.3.2).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(openai): convert responses tool choice to chat completions format (8c5f6e18)
  - fix(devin): parse field 8 header submessages, accumulate field 4 prompt tokens, and add field 28 usage fallback (b4749cb2)
  - test(devin): add unit test for devin oauth-model-alias channel routing (01483310)


## 7.2.159-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.159](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.159](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.159).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - perf(antigravity): cache and deduplicate model capability probe requests (e30de3d5)
  - feat(management): add plugin quota and declarative probe endpoints (b192f655)
  - feat(plugins): forward query parameters as metadata in auth provider start login (3c3938fe)


## 7.2.158-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.158](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.158](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.158).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(openai): process reasoning deltas before content in responses stream (c8ecb4f3)
  - fix(antigravity): keep active block open on empty text parts in claude stream (fd3e6623)
  - fix(auth): treat cloudflare 520-526 origin errors as transient upstream failures (9fad5055)


## 7.2.157-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.157](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.157](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.157).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(claude): preserve 1h cache ttl and beta header for subagent requests (6a73f396)
  - fix(openai): preserve prewarm input and allow named tool outputs in responses websocket (bd03aabc)
  - fix(openai): preserve nested error details and sequence numbers in responses stream (25913086)


## 7.2.156-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.156](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.156](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.156).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - feat(plugin): add host session affinity lookup callback (0796d6d1)
  - fix(claude): emit trailing usage chunk and aggregate stream usage (a59b1764)
  - feat(codex): support model-level quota cooling (b064b832)


## 7.2.155-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.155](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.155](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.155).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(docs): remove Infistar.ai sponsorship details from README files (d198db54)
  - fix(claude): default function parameters for tools without input schema (6e1f9ec4)
  - fix(antigravity): normalize gemini responseJsonSchema to responseSchema (dc21a426)


## 7.2.154-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.154](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.154](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.154).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(gemini): hide trailing text thought signatures from responses timeline (510c9c8f)
  - fix(codex): restore dotted collaboration tool names in multi-agent v2 (82f4f370)
  - fix(antigravity): default to short connections and harden connection pool lifecycle (fixes #5494) (d5397905)


## 7.2.152-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.152](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.152](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.152).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - chore(models): remove gpt-5.4 and gpt-5.4-mini models (31ec4362)
  - fix(aistudio): normalize thinking level to uppercase (9dfddd61)
  - fix(watcher): preserve concurrent file updates during auth snapshot rescans (084f25c7)


## 7.2.151-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.151](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.151](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.151).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(codex): preserve empty supported_reasoning_levels array (5208aec7)
  - **Full Changelog**: https://github.com/router-for-me/CLIProxyAPI/compare/v7.2.150...v7.2.151


## 7.2.149-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.149](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.149](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.149).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(auth): prevent individual model quota cooldowns from blocking credential (09471dd9)
  - feat(session): derive distinct branch session ID, parent lineage on Merkle LCP forks, and enhance Codex fork/subagent affinity (#5418) (#5454) (e899f0e5)
  - chore: remove sponsorship images for Claude API and Code0 from README files (ebbce50e)


## 7.2.147-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.147](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.147](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.147).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(store): close git repos during recovery (b908ed5d)
  - Merge pull request #5356 from router-for-me/store (9654894c)
  - docs(readme): remove LMU sponsor (81e1b537)


## 7.2.146-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.146](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.146](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.146).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - Merge pull request #5273 from esokullu/codex/add-webbrain-project (f0de1d00)
  - fix(claude): emit message_delta when openai streaming finish reason is omitted (677dbe1d)
  - fix(claude): fallback to array index when tool call index is omitted (be1763e5)


## 7.2.145-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.145](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.145](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.145).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(auth): preserve round-robin successor across ready view rebuilds (7bc16ee3)
  - Revert "fix(home): allow home config to override default port" (3e20d662)
  - fix(gemini): add default items schema for tool array definitions (b5cde4ba)


## 7.2.143-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.143](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.143](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.143).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix: update Infistar registration links in README files (ba200aef)
  - fix(home): allow home config to override default port (1502ac82)
  - fix(xai): inline local refs and broaden codex app tool normalization (2555cde2)


## 7.2.142-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.142](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.142](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.142).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - feat: observe upstream provider quota signals (#5211) (ca601db0)
  - fix(pluginhost): add plugin quiesce handling with safe rollback during hot reload (ba510f85)
  - feat(github): resolve GitHub token for release checks and asset updates (e1bf8939)


## 7.2.141-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.141](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.141](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.141).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(xai): map image_generation tool_choice to required (d2742c5f)
  - fix(xai): preserve auto when rewriting image-only allowed_tools (fba1ff24)
  - fix(xai): keep forced image_generation from other tools (6f4b6dc5)


## 7.2.140-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.140](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.140](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.140).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - feat(auth): normalize credential metadata keys (e04d620c)
  - fix(registry): detect gemini interactions changes (71c3c144)
  - fix(xai): keep image_generation on grok-4.6+ conversation requests (dfdf183f)


## 7.2.139-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.139](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.139](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.139).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - feat(models): add Gemini 3.7 Flash model registrations to model registry (85e7add6)
  - feat(auth): add credential retry round contract (601ca430)
  - feat(auth): add retry round credential filtering (0a14eb70)


## 7.2.137-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.137](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.137](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.137).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix: remove temporarily hidden sponsorship details from README files (55397bf6)
  - fix(executor): prepend empty user turn for model-first Gemini/Antigravity requests (#4959) (#5048) (62f5a279)
  - fix(antigravity): attach sibling tool images to the nearest functionResponse (#5075) (79ef3618)


## 7.2.136-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.136](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.136](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.136).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(claude): keep Fable-only rate limits model scoped (a8f9814a)
  - add bestproxy sponser (78154496)
  - fix(websocket): drop consumed compaction triggers (45c90e8d)


## 7.2.135-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.135](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.135](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.135).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - Refactor cooling management across configuration and handlers (5bffd151)
  - chore(models): update GPT-5.6 context limits in registry metadata (745fb38d)
  - Merge pull request #5026 from router-for-me/cooling (856ddd8d)


## 7.2.134-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.134](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.134](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.134).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(claude,gemini,openai): preserve upstream stream errors when no data payload is emitted (92f03e68)
  - feat(claude): map OpenAI `service_tier` to Claude `speed` in responses requests (7eefab98)
  - test(antigravity): cover schema sanitizer semantics (e23395a9)


## 7.2.133-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.133](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.133](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.133).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - perf(api): skip inactive request interceptors (970529b6)
  - perf(openai): reduce websocket transcript merge allocations (f9bd9def)
  - test(openai): harden websocket transcript allocation coverage (f8bcd1cc)


## 7.2.132-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.132](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.132](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.132).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(docs): update FennoAI sponsorship details and links in README files (a40d0e6e)
  - fix(docs): update RunAPI registration links in README files (d757063c)
  - feat(registry): add Gemini 3.7 Flash High model definition (7ea9c670)


## 7.2.131-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.131](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.131](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.131).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(openai): avoid JSON copies in websocket responses tool-call repair path (75d2c4a4)
  - fix(translator): drop Gemini hidden thought parts during request conversion (8b54db36)
  - feat(config): add per-credential request-retry override support (6f2cea94)


## 7.2.130-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.130](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.130](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.130).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(openai): handle premature SSE stream termination with terminal error emission (522b4de5)
  - fix(codex): preserve multi-agent-v2 namespace handling across incremental websocket turns (b08fe3b4)
  - feat(management): add request-scoped proxy override for APICall (17a479a8)


## 7.2.129-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.129](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.129](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.129).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(runtime): close per-request uTLS HTTP/2 connections with request context (5d9b6299)
  - feat(plugin): add schema-v3 stream chunk contract to omit payload request bodies (ba5ab795)
  - perf(antigravity): index reasoning replay requests (9eedbc27)


## 7.2.128-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.128](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.128](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.128).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(auth): rotate keys after DeepSeek insufficient balance (45ffd115)
  - fix(auth): rotate DeepSeek authentication failures (d0d77182)
  - fix(auth): prioritize rate-limit status over error body (9c8e4a07)


## 7.2.127-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.127](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.127](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.127).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(claude): recover malformed OAuth MCP aliases when reverse-remapping Claude tool names (93c378b7)
  - fix(openai): preserve assistant content when converting Responses tool-call turns (ecc9aa72)
  - **Full Changelog**: https://github.com/router-for-me/CLIProxyAPI/compare/v7.2.126...v7.2.127


## 7.2.125-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.125](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.125](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.125).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - Add a no-copy GJSON parse helper (ea8882bf)
  - Reduce Antigravity request amplification for large payloads (b7a44152)
  - Avoid copying large payloads in Antigravity reads (99929209)


## 7.2.123-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.123](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.123](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.123).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - feat(docs): add Infistar.ai sponsorship information and logo to documentation (148eff20)
  - fix(xai): remap bad-credentials 403s to unauthorized (dd67f56f)
  - chore(.gitignore): add missing entries for AGENTS.override.md, .gocache, and .gitnexus (a4a87735)


## 7.2.121-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.121](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.121](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.121).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - feat(codex): add model-level `is-compat` flag to rewrite MultiAgentV2 `agent_message` for Responses-compatible endpoints (e5ea945e)
  - feat(codex): add model-level `is-compat` flag to rewrite MultiAgentV2 `agent_message` for Responses-compatible endpoints (7fef08ea)
  - fix(responses): correct request wrapper detection in antigravity response conversion (94808f10)


## 7.2.120-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.120](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.120](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.120).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - feat(xai): bump client version to 0.2.120 and include Grok Shell auth headers on XAI requests (e400d719)
  - fix(home): preserve requested usage metadata before auth preparation (076ec64c)
  - fix(claude): skip context management when thinking is disabled (533b69e3)


## 7.2.119-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.119](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.119](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.119).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(openai): drop OpenAI stream chunks after `[DONE]` (690f93dc)
  - **Full Changelog**: https://github.com/router-for-me/CLIProxyAPI/compare/v7.2.118...v7.2.119


## 7.2.116-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.116](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.116](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.116).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - Update README_CN.md (0eddcff5)
  - fix(codex): hydrate missing `response.completed` output item IDs (134a6673)
  - Merge pull request #4451 from madhavajay/add-alex (481c7265)


## 7.2.115-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.115](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.115](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.115).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - feature(codex): Normalize invalid sub2api message item IDs during Codex input sanitization (8d675e69)
  - feat(codex): support `max-context-length` overrides for configured models (a303fd86)
  - feat(executor): normalize OpenAI tool results for text-only compatibility models (13435c93)


## 7.2.113-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.113](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.113](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.113).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - feat: add sponser LMU (d9460a8d)
  - feat(executor): introduce Kimi Thinking Replay cache and continuity mechanisms (8c37dd98)
  - feat(codex): add Alpha Search API key support with configurable endpoint (198a2673)


## 7.2.111-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.111](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.111](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.111).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(auth): refresh Home credentials before 401 retry (f179a0f4)
  - feat(models): add Kimi K3 256K and extend Kimi K3 configuration (7d00936a)
  - fix: recover Home OAuth credentials after 401 (4db8e120)


## 7.2.109-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.109](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.109](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.109).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(cliproxy): simplify Codex model resolution and enhance test coverage (928478e4)
  - **Full Changelog**: https://github.com/router-for-me/CLIProxyAPI/compare/v7.2.108...v7.2.109


## 7.2.104-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.104](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.104](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.104).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - feat(home): enhance client recovery and dispatch handling with new state management and error reporting (8eed5f1b)
  - feat(home): update concurrency release logic to include takeover eligibility state in error handling (3b4f4cf1)
  - feat(home): improve error handling in cluster discovery and enhance GetConfig tests (f943926f)


## 7.2.103-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.103](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.103](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.103).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - feat(util): add `NormalizeClaudeToolInputSchema` for input schema normalization (59aa35a4)
  - feat(store): add guard for watcher-originated auth file deletions (e49b1cc7)
  - fix(auth): prefer native client session signals for affinity (a97b1ae6)


## 7.2.102-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.102](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.102](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.102).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - Add Claude Dialects to 'Who is with us?' (9ffc3baa)
  - Mention public site claude-dialects.cc (87750f9e)
  - perf(codex): make replay prefix fingerprints incremental (6cdd51fc)


## 7.2.100-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.100](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.100](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.100).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(pluginhost): stabilize Windows plugin response buffer (520cfa10)
  - feat(logging): add debug logging for OAuth selection in home execution (3727d87c)
  - Merge pull request #4553 from router-for-me/log (5ac5debd)


## 7.2.99-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.99](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.99](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.99).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - feat(models): add Codex client model catalog and response builder (71d59129)
  - feat(models): add Claude client model catalog and response builder (0296600b)
  - feat(live): add Codex Live session handler and sideband support (46172dd4)


## 7.2.97-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.97](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.97](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.97).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(responses): preserve context across websocket transport changes (e05ae094)
  - fix(xai): preserve compacted websocket transcript state (840ba5dc)
  - fix(responses): commit websocket tool cache atomically (a661172b)


## 7.2.95-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.95](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.95](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.95).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - perf(translator): optimize tool handling in OpenAI translator requests (3ad6dfe3)
  - perf(executor): improve token counting by introducing `countXAIInputTokens` (cb110ad4)
  - feat(executor): add Claude input token state handling and token estimation logic (f3e36f19)


## 7.2.88-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.88](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.88](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.88).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(executor): normalize Kimi upstream model ID to canonical k3 (8bafd854)
  - feat(kimi): route Claude requests through Claude executor in Kimi (70c4bd78)
  - Merge pull request #4419 from mikewong23571/fix/kimi-upstream-model-normalization (93d74a89)


## 7.2.86-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.86](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.86](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.86).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - feat(executor): add root union type normalization and extended tests (2f80cb9a)
  - feat(executor): add normalization for parallel tool calls in Codex executors (81d70f5d)
  - **Full Changelog**: https://github.com/router-for-me/CLIProxyAPI/compare/v7.2.85...v7.2.86


## 7.2.81-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.81](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.81](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.81).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - feat(kimi): use dynamic version from buildinfo for API headers (106270be)
  - **Full Changelog**: https://github.com/router-for-me/CLIProxyAPI/compare/v7.2.80...v7.2.81


## 7.2.80-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.80](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.80](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.80).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix: publish usage event for xAI images/generations path (9f500aef)
  - Merge remote-tracking branch 'origin/pr-4344' into dev (3cb2d27d)
  - fix: complete xAI image usage reporting (466cee6e)


## 7.2.77-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.77](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.77](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.77).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - feat(translator): disambiguate and deduplicate tool names in request/response workflows (c8803713)
  - **Full Changelog**: https://github.com/router-for-me/CLIProxyAPI/compare/v7.2.76...v7.2.77


## 7.2.73-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.73](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.73](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.73).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(codex): gate tool search by model providers (ceaeb75d)
  - fix(codex): require model template for tool search (e73aad2e)
  - Merge pull request #4278 from huahai0202/fix/disable-custom-tool-search (7efe8b39)


## 7.2.71-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.71](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.71](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.71).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - feat(xai): encrypted reasoning replay for Responses/Claude with hardened cache (041816c2)
  - refactor(xai): remove unused assistant content equal helpers (dc551b7d)
  - feat(codex): pass Gin context to auth selection for Alpha search (55f4d6ed)


## 7.2.67-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.67](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.67](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.67).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - feat(executor): enhance `cache_tokens` handling and extend parsing logic with alias normalization (2075f77c)
  - **Full Changelog**: https://github.com/router-for-me/CLIProxyAPI/compare/v7.2.66...v7.2.67


## 7.2.66-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.66](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.66](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.66).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - feat(executor, handlers): enhance websocket output restoration and compact compaction logic (aa05fb27)
  - feat(executor): add `using_api` attribute support for API path toggle and enhance test coverage (e99a2056)
  - **Full Changelog**: https://github.com/router-for-me/CLIProxyAPI/compare/v7.2.65...v7.2.66


## 7.2.61-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.61](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.61](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.61).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(xai): prevent Desktop hang on complex tool schemas and set free-usage Retry-After (0df267ad)
  - Merge pull request #4157 from Wraient/fix/xai-desktop-tool-schema-and-free-usage-retry (bf25331c)
  - **fix(xai): improve namespace-specific tool parameter handling and simplify Codex automation schema** (ca67caf0)


## 7.2.52-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.52](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.52](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.52).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(auth): handle `invalid_grant` errors with retry suspension logic (3aa42a6f)
  - test(executor): add unit test to validate complete SSE event passthrough in Claude executor (ab6ed392)
  - feat(translator): enhance Claude tool response handling with structured content parsing (dc77bf4d)


## 7.2.51-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.51](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.51](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.51).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix: allow management access in example API key safe mode (df080389)
  - feat(config): default enable WebsocketAuth in LoadConfigOptional and ParseConfigBytes (49094932)
  - Merge pull request #4107 from router-for-me/safemode (22bb89a4)


## 7.2.50-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.50](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.50](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.50).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - feat(docs): add Claude API sponsorship information to README files (c1b952da)
  - fix(docs): correct link formatting for Claude API sponsorship in README (00787ef9)
  - fix(docs): correct formatting and wording for Claude API sponsorship in README files (87c091e2)


## 7.2.49-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.49](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.49](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.49).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - Improve reasoning content handling in response logic (611d65ea)
  - Merge pull request #4069 from TooYoungTooSimp/patch-1 (e681910c)
  - feat(plugin): add methods for auth provider handling and plugin metadata retrieval (e1302645)


## 7.2.48-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.48](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.48](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.48).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(registry): add Claude Sonnet 5 model metadata (956ce7cf)
  - fix(registry): add Claude Sonnet 5 model metadata by @wolfiesch in https://github.com/router-for-me/CLIProxyAPI/pull/4070
  - @wolfiesch made their first contribution in https://github.com/router-for-me/CLIProxyAPI/pull/4070


## 7.2.47-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.47](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.47](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.47).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(auth): repair force-mapped Responses SSE framing for WS forwarder (150e7f0d)
  - Merge pull request #4051 from sususu98/codex/fix-force-mapped-antigravity-sse-rewriter (95b7cd42)
  - fix(responses): full transcript replay on WS-to-SSE Codex paths (8f686345)


## 7.2.46-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.46](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.46](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.46).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - feat(pluginstore): add API URL to ReleaseAsset and update asset download logic (3ea7f189)
  - feat(auth): streamline GitHub token handling and enhance download asset logic (89708731)
  - feat(pluginstore): refactor installation tests to improve asset download logic and error handling (caf70529)


## 7.2.43-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.43](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.43](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.43).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - feat(executor): improve downstream response ID rewrite and add test for repeated response scenarios (2fa4dabe)
  - docs(README): add CyberPay to partners section with multilingual updates (b05a27e4)
  - **Full Changelog**: https://github.com/router-for-me/CLIProxyAPI/compare/v7.2.42...v7.2.43


## 7.2.42-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.42](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.42](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.42).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - feat(pluginhost): enhance plugin version management and logging for hot reload (6a59d645)
  - Merge pull request #4009 from router-for-me/plugin (4c0c6029)
  - feat(pluginhost): enhance plugin version management and logging for hot reload by @hkfires in https://github.com/router-for-me/CLIProxyAPI/pull/4009


## 7.2.37-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.37](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.37](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.37).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - refactor(pluginhost): replace `Snapshot().records` with `activeRecords` for improved filtering (b53d1e95)
  - **Full Changelog**: https://github.com/router-for-me/CLIProxyAPI/compare/v7.2.36...v7.2.37


## 7.2.32-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.32](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.32](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.32).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - feat(home): enhance plugin management and synchronization (e9a11db7)
  - Merge pull request #3973 from router-for-me/home (b89c594a)
  - feat(home): enhance plugin management and synchronization by @hkfires in https://github.com/router-for-me/CLIProxyAPI/pull/3973


## 7.2.30-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.30](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.30](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.30).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - feat(runtime): add Claude Code session handling with caching and tests (7c390a7a)
  - feat(translator): wrap message-level system roles as user-visible reminders (f1ed8912)
  - **Full Changelog**: https://github.com/router-for-me/CLIProxyAPI/compare/v7.2.29...v7.2.30


## 7.2.27-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.27](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.27](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.27).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(claude): bypass signature sanitizer for non-Claude models (#3946) (1f2504eb)
  - fix(claude): bypass signature sanitizer for non-Claude models by @sususu98 in https://github.com/router-for-me/CLIProxyAPI/pull/3946
  - **Full Changelog**: https://github.com/router-for-me/CLIProxyAPI/compare/v7.2.26...v7.2.27


## 7.2.26-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.26](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.26](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.26).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - feat(api): refactor provider key logic for API key usage and add test for compatibility grouping (369e560f)
  - **Full Changelog**: https://github.com/router-for-me/CLIProxyAPI/compare/v7.2.25...v7.2.26


## 7.2.22-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.22](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.22](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.22).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - fix(registry): Conform Claude models listing to Anthropic API schema (f5484b09)
  - fix(registry): Emit Claude model created_at as RFC 3339 string (e3301ecc)
  - feat(api): Route Anthropic /v1/models requests to the Claude format (c354f88f)


## 7.2.20-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.20](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.20](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.20).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - chore: remove Gemini CLI-related translator packages and logic (78ba8ba7)
  - feat(translator): preserve structured `tool_choice` in OpenAI response conversions (aed54adb)
  - feat(translator): preserve `input_image` details in OpenAI response conversion (aa2ad995)


## 7.2.16-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.16](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.16](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.16).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - feat(management): add test to validate priority preservation in auth file uploads (acaf250f)
  - test(translator): add tests to validate omission of top-level `output_text` in OpenAI responses (cde5081e)
  - feat(translator): add tests to validate trailing assistant prefill stripping and sanitize tool call IDs (dd49a520)


## 7.2.15-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.15](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.15](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.15).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - feat(translator): ensure tool uses stay adjacent to tool results in message generation (f23fb122)
  - **Full Changelog**: https://github.com/router-for-me/CLIProxyAPI/compare/v7.2.14...v7.2.15


## 7.2.7-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.7](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.7](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.7).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - feat(executor): sanitize web search tool domains to meet Anthropic requirements (844b8559)
  - feat(util): normalize Claude tool_result content and improve Gemini integration (2406daf3)
  - **Full Changelog**: https://github.com/router-for-me/CLIProxyAPI/compare/v7.2.6...v7.2.7


## 7.2.5-1

- Sync upstream image [eceasy/cli-proxy-api:v7.2.5](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.2.5](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.2.5).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - feat(auth): add config API key exclusion management with tests (f85768ee)
  - feat(videos): add video authentication binding and update handler behavior (bbef8da4)
  - **Full Changelog**: https://github.com/router-for-me/CLIProxyAPI/compare/v7.2.4...v7.2.5


## 7.1.75-1

- Sync upstream image [eceasy/cli-proxy-api:v7.1.75](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.1.75](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.1.75).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - chore(docker): simplify `.dockerignore` patterns by removing wildcard entries (b94178bf)
  - feat(translator): consolidate mid-conversation system messages into initial system content (d6c4fc2d)
  - Add plugin delete management endpoint (c5cfdb15)


## 7.1.74-1

- Sync upstream image [eceasy/cli-proxy-api:v7.1.74](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.1.74](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.1.74).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - `CLIProxyAPI_<version>_freebsd_aarch64_no-plugin.tar.gz` is the FreeBSD arm64 build. It is built without CGO and does not support dynamic library plugins.
  - feat(antigravity): bridge Claude WebSearch to native googleSearch (48dcadd9)
  - Merge pull request #3824 from sususu98/codex/antigravity-websearch-native-minimal (94c5a7fd)
  - [codex] Bridge Claude WebSearch to Antigravity googleSearch by @sususu98 in https://github.com/router-for-me/CLIProxyAPI/pull/3824


## 7.1.68-1

- Sync upstream image [eceasy/cli-proxy-api:v7.1.68](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.1.68](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.1.68).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - **Full Changelog**: https://github.com/router-for-me/CLIProxyAPI/compare/v7.1.67...v7.1.68


## 7.1.66-1

- Sync upstream image [eceasy/cli-proxy-api:v7.1.66](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.1.66](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.1.66).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - feat(auto-updater): refactor skip logic and add unit tests for autoUpdateSkipReason by @hkfires in https://github.com/router-for-me/CLIProxyAPI/pull/3795
  - **Full Changelog**: https://github.com/router-for-me/CLIProxyAPI/compare/v7.1.65...v7.1.66


## 7.1.61-1

- Sync upstream image [eceasy/cli-proxy-api:v7.1.61](https://hub.docker.com/r/eceasy/cli-proxy-api).
- Upstream project: [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI).
- Upstream release: [v7.1.61](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v7.1.61).
- Upstream changelog summary:
  - `CLIProxyAPI_<version>_linux_<arch>.tar.gz` is the default Linux build. It supports dynamic library plugins and is built against a GLIBC 2.17 baseline.
  - `CLIProxyAPI_<version>_linux_<arch>_no-plugin.tar.gz` is the portable Linux build for musl-based or older systems such as OpenWrt. It does not support dynamic library plugins.
  - fix(logging): track Codex backend request IDs by @shoucandanghehe in https://github.com/router-for-me/CLIProxyAPI/pull/3788
  - @shoucandanghehe made their first contribution in https://github.com/router-for-me/CLIProxyAPI/pull/3788
  - **Full Changelog**: https://github.com/router-for-me/CLIProxyAPI/compare/v7.1.60...v7.1.61


## 7.1.58-2

- Fix wrapper build on non-Alpine upstream images by installing `jq` with the available package manager.


## 7.1.58-1

- Sync upstream image to v7.1.58.


## 7.1.54-1

- Sync upstream image to v7.1.54.


## 7.1.50-1

- Sync upstream image to v7.1.50.


## 7.1.46-1

- Sync upstream image to v7.1.46.


## 7.1.45-1

- Sync upstream image to v7.1.45.


## 7.1.44-1

- Sync upstream image to v7.1.44.


## 7.1.43-1

- Sync upstream image to v7.1.43.


## 7.1.39-1

- Sync upstream image to v7.1.39.


## 7.1.37-1

- Sync upstream image to v7.1.37.


## 7.1.33-1

- Sync upstream image to v7.1.33.


## 7.1.31-1

- Sync upstream image to v7.1.31.


## 7.1.29-1

- Sync upstream image to v7.1.29.


## 7.1.25-1

- Sync upstream image to v7.1.25.


## 7.1.23-1

- Sync upstream image to v7.1.23.


## 7.1.22-1

- Sync upstream image to v7.1.22.


## 7.1.20-1

- Sync upstream image to v7.1.20.


## 7.1.19-1

- Sync upstream image to v7.1.19.


## 7.1.17-1

- Sync upstream image to v7.1.17.


## 7.1.15-1

- Sync upstream image to v7.1.15.


## 7.1.11-1

- Sync upstream image to v7.1.11.


## 7.1.5-1

- Sync upstream image to v7.1.5.


## 7.0.9-1

- Sync upstream image to v7.0.9.


## 7.0.6-1

- Sync upstream image to v7.0.6.


## 7.0.4-1

- Sync upstream image to v7.0.4.


## 7.0.0-1

- Sync upstream image to v7.0.0.


## 6.10.9-1

- Sync upstream image to v6.10.9.


## 6.10.8-1

- Sync upstream image to v6.10.8.


## 6.10.4-1

- Sync upstream image to v6.10.4.


## 6.10.1-1

- Sync upstream image to v6.10.1.


## 6.10.0-1

- Sync upstream image to v6.10.0.


## 6.9.45-1

- Sync upstream image to v6.9.45.


## 6.9.41-1

- Sync upstream image to v6.9.41.


## 6.9.40-1

- Sync upstream image to v6.9.40.


## 6.9.39-1

- Sync upstream image to v6.9.39.


## 6.9.38-1

- Sync upstream image to v6.9.38.


## 6.9.37-1

- Sync upstream image to v6.9.37.


## 6.9.36-1

- Sync upstream image to v6.9.36.


## 6.9.34-1

- Sync upstream image to v6.9.34.


## 6.9.31-1

- Sync upstream image to v6.9.31.


## 6.9.30-1

- Sync upstream image to v6.9.30.


## 6.9.29-1

- Sync upstream image to v6.9.29.


## 6.9.28-1

- Sync upstream image to v6.9.28.


## 6.9.27-1

- Sync upstream image to v6.9.27.


## 6.9.26-1

- Sync upstream image to v6.9.26.


## 6.9.24-1

- Sync upstream image to v6.9.24.


## 6.9.23-1

- Sync upstream image to v6.9.23.


## 6.9.22-1

- Sync upstream image to v6.9.22.


## 6.9.20-1

- Sync upstream image to v6.9.20.


## 6.9.18-1

- Sync upstream image to v6.9.18.


## 6.9.16-1

- Sync upstream image to v6.9.16.


## 6.9.15-1

- Sync upstream image to v6.9.15.


## 6.9.14-1

- Sync upstream image to v6.9.14.


## 6.9.10-1

- Sync upstream image to v6.9.10.


## 6.9.8-1

- Sync upstream image to v6.9.8.


## 6.9.7-1

- Sync upstream image to v6.9.7.


## 6.9.6-1

- Sync upstream image to v6.9.6.


## 6.9.5-1

- Sync upstream image to v6.9.5.


## 6.9.4-1

- Sync upstream image to v6.9.4.


## 6.9.3-1

- Sync upstream image to v6.9.3.


## 6.9.2-1

- Sync upstream image to v6.9.2.


## 6.9.1-1

- Sync upstream image to v6.9.1.


## 6.9.0-1

- Sync upstream image to v6.9.0.


## 6.8.55-1

- Sync upstream image to v6.8.55.


## 6.8.54-1

- Sync upstream image to v6.8.54.


## 6.8.53-1

- Sync upstream image to v6.8.53.


## 6.8.52-1

- Sync upstream image to v6.8.52.


## 6.8.51-1

- Sync upstream image to v6.8.51.


## 6.8.50-4

- Update management URL in docs.

## 6.8.50-3

- Update default management secret and redact API keys.
- Document management URL and default secret.

## 6.8.50-2

- Fix ingress entry path and remove python dependency.

## 6.8.50-1

- Initial release wrapping upstream eceasy/cli-proxy-api v6.8.50.
