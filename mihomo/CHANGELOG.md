# Changelog

## 1.19.36-1

- Sync upstream image [metacubex/mihomo:v1.19.36](https://hub.docker.com/r/metacubex/mihomo).
- Upstream project: [MetaCubeX/mihomo](https://github.com/MetaCubeX/mihomo).
- Upstream release: [v1.19.36](https://github.com/MetaCubeX/mihomo/releases/tag/v1.19.36).
- Upstream changelog summary:
  - 148bb6b3 feat: add sudoku v2 (tsudoku) support (#3643) by @saba-futai
  - 1c0a2ef6 feat: support `advertise-tags` for Tailscale outbound (#3632) by @ppanphper
  - 3324a289 feat: add Naive UoT support by @wwqgtxx
  - 4cd419e2 feat: add Naive outbound support by @wwqgtxx
  - 60d43709 feat: add Naive inbound support by @wwqgtxx
  - fb87c1a2 feat: add `mihomo yq` subcommand for the official binary by @wwqgtxx

## 1.19.35-1

- Sync upstream image [metacubex/mihomo:v1.19.35](https://hub.docker.com/r/metacubex/mihomo).
- Upstream project: [MetaCubeX/mihomo](https://github.com/MetaCubeX/mihomo).
- Upstream release: [v1.19.35](https://github.com/MetaCubeX/mihomo/releases/tag/v1.19.35).
- Upstream changelog summary:
  - 02415211 feat: allow disable redir-host mapping in fake-ip mode (#3496) by @i40e
  - 72214858 feat: allow configuring XHTTP HTTP/2 stream receive window (#3331) by @塵
  - c7af25ce feat: add WebSocket support to GOST relay (#3507) by @ztywyj
  - d569d9eb feat: support optional userkey for Snell v6 outbound (#3460) by @CatMsg
  - 0976eb6a fix: PROCESS-NAME/PROCESS-PATH rules miss when any process exits during the /proc search on Linux by @SoulOriginal
  - 100ff73a fix: correct msftncsi hostname typo in default fake-ip-filter (#3481) by @Livy Yao

## 1.19.34-1

- Sync upstream image [metacubex/mihomo:v1.19.34](https://hub.docker.com/r/metacubex/mihomo).
- Upstream project: [MetaCubeX/mihomo](https://github.com/MetaCubeX/mihomo).
- Upstream release: [v1.19.34](https://github.com/MetaCubeX/mihomo/releases/tag/v1.19.34).
- Upstream changelog summary:
  - 2d1a22e3 feat: support multiple users for shadowsocks listener (#3383) by @Romanov Caesar
  - f1f640b1 feat: add Snell version 6 support (outbound + inbound) (#3410) by @YONG
  - ff179c43 feat: add ss-password generation functionality to the command line tool (#3372) by @Zephyruso
  - 478af2a5 fix: auto route rules for tun by @wwqgtxx
  - 5b79f3c3 fix: tfo-go not working on go1.26.9+ and go1.27.2+ by @wwqgtxx
  - 6780eeeb fix: prevent SOCKS domain length arithmetic overflow (#3359) by @SaladDay


## 1.19.33-1

- Sync upstream image [metacubex/mihomo:v1.19.33](https://hub.docker.com/r/metacubex/mihomo).
- Upstream project: [MetaCubeX/mihomo](https://github.com/MetaCubeX/mihomo).
- Upstream release: [v1.19.33](https://github.com/MetaCubeX/mihomo/releases/tag/v1.19.33).
- Upstream changelog summary:
  - 2df147b9 feat: support `dns-mode` for tun (#3288) by @Chenx Dust
  - 349af191 fix: the embedded shadowsocks listener can't be closed (#3314) by @Token
  - 80101933 fix: bound doh dials so ones the query gave up on cannot pile up (#3274) by @Cassian433
  - 94b13aed fix: dialer-proxy cycle check takes quadratic time and memory (#3315) by @Token
  - c4e81869 fix: CVE-2026-97031 for crypto/tls by @wwqgtxx
  - df1b07af fix: a sub-millisecond URL test is reported as a failure (#3316) by @Token


## 1.19.32-1

- Sync upstream image [metacubex/mihomo:v1.19.32](https://hub.docker.com/r/metacubex/mihomo).
- Upstream project: [MetaCubeX/mihomo](https://github.com/MetaCubeX/mihomo).
- Upstream release: [v1.19.32](https://github.com/MetaCubeX/mihomo/releases/tag/v1.19.32).
- Upstream changelog summary:
  - 3025efad feat: add load-balance hash-key to pin a session on the inbound user (#3133) by @简直蠢丶
  - 409ee57e fix: populate HWCap from auxv on linux by @artbred
  - 41b8a059 fix: account for TCP options in effective MSS by @wwqgtxx
  - 5019cc09 fix: potential race condition in c.idleSession.Len() in idleCleanupExpTime() for anytls (#3225) by @Chenx Dust
  - 60f70cec fix: align unconnected UDP and raw IP ICMP errors with Linux for mipstack by @wwqgtxx
  - 88dcbf7f fix: default listener tun to mips stack (#3264) by @Jiawen Geng


## 1.19.31-1

- Sync upstream image [metacubex/mihomo:v1.19.31](https://hub.docker.com/r/metacubex/mihomo).
- Upstream project: [MetaCubeX/mihomo](https://github.com/MetaCubeX/mihomo).
- Upstream release: [v1.19.31](https://github.com/MetaCubeX/mihomo/releases/tag/v1.19.31).
- Upstream changelog summary:
  - dca26db0 feat: add EasyTier outbound (#3194) by @MiaM1ku
  - ab405bad feat: support `stack: mips` in tun configuration by @wwqgtxx
  - 390870c7 feat: support `identity-secret` for ZeroTier by @wwqgtxx
  - 0159cf47 fix: restore hysteria v1 udp handling (#3178) by @Chenx Dust
  - 04366507 fix: close connection after error handling in doq by @wwqgtxx
  - 06b2c5b8 fix: close connection after error handling in mkcp outbound by @wwqgtxx


## 1.19.30-1

- Sync upstream image [metacubex/mihomo:v1.19.30](https://hub.docker.com/r/metacubex/mihomo).
- Upstream project: [MetaCubeX/mihomo](https://github.com/MetaCubeX/mihomo).
- Upstream release: [v1.19.30](https://github.com/MetaCubeX/mihomo/releases/tag/v1.19.30).
- Upstream changelog summary:
  - e889b689 feat: support H2C and QUICv2 sniffing (#3036) by @Kosta
  - 05b5334c feat: add `handshake-timeout` for hysteria2 by @wwqgtxx
  - 1265cb9a feat: add `ip-stack` option for masque outbound by @wwqgtxx
  - 4ad27d81 feat: add `ip-stack` option for ZeroTier by @wwqgtxx
  - 8453e589 feat: support AmneziaWG v3.0 by @wwqgtxx
  - 8b76447b feat: add `ip-stack` option for wireguard outbound by @wwqgtxx


## 1.19.29-1

- Sync upstream image [metacubex/mihomo:v1.19.29](https://hub.docker.com/r/metacubex/mihomo).
- Upstream project: [MetaCubeX/mihomo](https://github.com/MetaCubeX/mihomo).
- Upstream release: [v1.19.29](https://github.com/MetaCubeX/mihomo/releases/tag/v1.19.29).
- Upstream changelog summary:
  - bd749c65 feat: sync anytls v0.0.13 (#2990) by @anytls
  - e26714a1 feat: support TLS rekey fix, data-ciphers negotiation, tls-crypt-v2 for OpenVPN (#2989) by @Lanlan13-14
  - 0e7c3c79 feat: support restls for anytls outbound and listener by @wwqgtxx
  - 2b2bdf6d feat: support jls for shadowsocks outbound and listener by @wwqgtxx
  - 5677fd38 feat: add `name-cert-verify` to support separate certificate verification name by @wwqgtxx
  - 611a4481 feat: support jls for vmess/vless/trojan outbound and listener by @wwqgtxx


## 1.19.28-1

- Sync upstream image [metacubex/mihomo:v1.19.28](https://hub.docker.com/r/metacubex/mihomo).
- Upstream project: [MetaCubeX/mihomo](https://github.com/MetaCubeX/mihomo).
- Upstream release: [v1.19.28](https://github.com/MetaCubeX/mihomo/releases/tag/v1.19.28).
- Upstream changelog summary:
  - ea19cda0 feat: add `rematch` outbound type and `REMATCH-NAME` rule type (#2862) by @Peter Solomon
  - d20e8508 feat: support custom peer-info for openvpn outbound (#2926) by @Easy-Ez
  - 1686d563 feat: convert support `session-table` and `session-length` for `xhttp-opts` fields (#2889) by @legiz-ru
  - 01111ffa feat: add `handshake-timeout` for masque by @wwqgtxx
  - 1c4f7c4d feat: support shadow-tls for snell by @wwqgtxx
  - 1f80d915 feat: support `session-table` and `session-length` for xhttp client by @wwqgtxx


## 1.19.27-1

- Sync upstream image to v1.19.27.


## 1.19.26-1

- Sync upstream image to v1.19.26.


## 1.19.25-1

- Sync upstream image to v1.19.25.


## 1.19.24-1

- Sync upstream image to v1.19.24.


## 1.19.23-1

- Sync upstream image to v1.19.23.


## 1.19.22-1

- Sync upstream image to v1.19.22.


## 1.19.21-10

- Sync upstream image to v1.19.21.


## 1.19.21-9

- Expose external controller to LAN and add default secret.

## 1.19.21-8

- Fix entrypoint to run /mihomo.

## 1.19.21-7

- Restore default config template and avoid mountpoint removal errors.

## 1.19.21-6

- Restore host_pid/host_ipc settings.

## 1.19.21-5

- Drop host_pid/host_ipc and set explicit capabilities.

## 1.19.21-4

- Remove bundled default config template.

## 1.19.21-3

- Update privileged schema to list format.

## 1.19.21-2

- Update default config template.

## 1.19.21-1

- Initial Home Assistant add-on wrapper for metacubex/mihomo v1.19.21.
