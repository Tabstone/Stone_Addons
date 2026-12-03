# Changelog

## 1.28.10-1

- Add the SideRelay Docker portal as a Home Assistant add-on.
- Wrap the upstream Docker release [docker-v1.28.10](https://github.com/arkemys-consulting/SideRelay/releases/tag/docker-v1.28.10).
- Persist the upstream data and secret volumes directly under `/config/data` and `/config/secrets`.
- Keep the upstream `10001:10001` runtime user and expose the portal on port `18785`.
- Upstream project: [arkemys-consulting/SideRelay](https://github.com/arkemys-consulting/SideRelay).
