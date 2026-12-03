from __future__ import annotations

import json
import os
import re
import textwrap
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class AddonUpdate:
    slug: str
    image: str
    version_env: str
    tag_env: str
    upstream_repo: str | None
    image_page: str | None = None
    release_prefix: str = ""
    built_image: bool = False
    track_commit: bool = False
    upstream_file: str | None = None


UPDATES = [
    AddonUpdate("trendradar", "wantcat/trendradar", "TRENDRADAR_VERSION", "TRENDRADAR_TAG", "sansan0/TrendRadar"),
    AddonUpdate("trendradar-mcp", "wantcat/trendradar-mcp", "TRENDRADAR_MCP_VERSION", "TRENDRADAR_MCP_TAG", "sansan0/TrendRadar"),
    AddonUpdate("cpa-manager-plus-full", "seakee/cpa-manager-plus", "CPA_MANAGER_PLUS_VERSION", "CPA_MANAGER_PLUS_TAG", "seakee/CPA-Manager-Plus"),
    AddonUpdate("cpa-manager-plus-panel", "seakee/cpa-manager-plus", "CPA_MANAGER_PLUS_VERSION", "CPA_MANAGER_PLUS_TAG", "seakee/CPA-Manager-Plus"),
    AddonUpdate("drpy-node", "ghcr.io/hjdhnx/drpy-node", "DRPY_NODE_VERSION", "DRPY_NODE_TAG", "hjdhnx/drpy-node", "https://github.com/users/hjdhnx/packages/container/package/drpy-node"),
    AddonUpdate("atvloadly", "ghcr.io/bitxeno/atvloadly", "ATVLOADLY_VERSION", "ATVLOADLY_TAG", "bitxeno/atvloadly", "https://github.com/bitxeno/atvloadly/pkgs/container/atvloadly"),
    AddonUpdate("microsoft-rewards-script", "ghcr.io/thenetsky/microsoft-rewards-script", "MICROSOFT_REWARDS_SCRIPT_VERSION", "MICROSOFT_REWARDS_SCRIPT_TAG", "TheNetsky/Microsoft-Rewards-Script", "https://github.com/TheNetsky/Microsoft-Rewards-Script/pkgs/container/microsoft-rewards-script"),
    AddonUpdate("tvbox-auxiliary", "ghcr.io/nuu987/tvbox-auxiliary", "TVBOX_AUXILIARY_VERSION", "TVBOX_AUXILIARY_TAG", "nuu987/tvbox-auxiliary", "https://github.com/nuu987/tvbox-auxiliary/pkgs/container/tvbox-auxiliary"),
    AddonUpdate("workbuddy-manager", "ghcr.io/ithtelab/workbuddy-manager", "WORKBUDDY_MANAGER_VERSION", "WORKBUDDY_MANAGER_TAG", "ithtelab/workbuddy-manager", "https://github.com/ithtelab/workbuddy-manager/pkgs/container/workbuddy-manager"),
    AddonUpdate("cli-proxy-api", "eceasy/cli-proxy-api", "CLI_PROXY_API_VERSION", "CLI_PROXY_API_TAG", "router-for-me/CLIProxyAPI"),
    AddonUpdate("mihomo", "metacubex/mihomo", "MIHOMO_VERSION", "MIHOMO_TAG", "MetaCubeX/mihomo"),
    AddonUpdate("metacubexd", "ghcr.io/metacubex/metacubexd", "METACUBEXD_VERSION", "METACUBEXD_TAG", "MetaCubeX/metacubexd", "https://github.com/MetaCubeX/metacubexd/pkgs/container/metacubexd"),
    AddonUpdate("sub2api", "weishaw/sub2api", "SUB2API_VERSION", "SUB2API_TAG", "Wei-Shaw/sub2api"),
    AddonUpdate(
        "magpie",
        "ghcr.io/yetone/magpie",
        "MAGPIE_VERSION",
        "MAGPIE_TAG",
        "yetone/magpie",
        "https://github.com/yetone/magpie/pkgs/container/magpie",
    ),
    AddonUpdate(
        "sideimpactor",
        "ghcr.io/tabstone/stone_addons-sideimpactor",
        "SIDEIMPACTOR_VERSION",
        "SIDEIMPACTOR_TAG",
        "lbr77/SideImpactor",
        "https://github.com/Tabstone/Stone_Addons/pkgs/container/stone_addons-sideimpactor",
        built_image=True,
        track_commit=True,
        upstream_file="upstream.env",
    ),
    AddonUpdate(
        "siderelay",
        "ghcr.io/tabstone/stone_addons-siderelay",
        "SIDERELAY_VERSION",
        "SIDERELAY_TAG",
        "arkemys-consulting/SideRelay",
        "https://github.com/Tabstone/Stone_Addons/pkgs/container/stone_addons-siderelay",
        release_prefix="docker-v",
        built_image=True,
        upstream_file="upstream.env",
    ),
]


def github_api_json(path: str) -> dict | list | None:
    token = os.environ.get("GH_API_TOKEN") or os.environ.get("GITHUB_TOKEN")
    request = urllib.request.Request(f"https://api.github.com{path}")
    request.add_header("Accept", "application/vnd.github+json")
    request.add_header("User-Agent", "Stone-Addons-Upstream-Sync")
    if token:
        request.add_header("Authorization", f"Bearer {token}")
    try:
        with urllib.request.urlopen(request, timeout=15) as response:
            return json.loads(response.read().decode("utf-8"))
    except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError, json.JSONDecodeError):
        return None


def image_url(update: AddonUpdate) -> str:
    image = update.image
    if update.image_page:
        return update.image_page
    if image.startswith("ghcr.io/"):
        parts = image.split("/")
        if len(parts) >= 3:
            owner = parts[1]
            package = parts[-1]
            return f"https://github.com/users/{owner}/packages/container/package/{package}"
        return f"https://{image}"
    return f"https://hub.docker.com/r/{image}"


def version_candidates(image_tag: str, upstream: str, release_prefix: str = "") -> list[str]:
    values = [image_tag, upstream]
    for value in (image_tag, upstream):
        stripped = value[1:] if value.startswith("v") else value
        if value.startswith("v"):
            values.append(value[1:])
        elif re.match(r"^\d+\.\d+\.\d+", value):
            values.append(f"v{value}")
        if re.match(r"^\d+\.\d+$", stripped):
            values.extend([f"{stripped}.0", f"v{stripped}.0"])
    if release_prefix:
        for value in tuple(values):
            if value.startswith(release_prefix):
                continue
            stripped = value[1:] if value.startswith("v") else value
            prefixed = f"{release_prefix}{stripped}"
            if prefixed not in values:
                values.append(prefixed)
    unique = []
    for value in values:
        if value and value not in unique:
            unique.append(value)
    return unique


def find_release(repo: str, candidates: list[str]) -> dict | None:
    for tag in candidates:
        encoded = urllib.parse.quote(tag, safe="")
        release = github_api_json(f"/repos/{repo}/releases/tags/{encoded}")
        if isinstance(release, dict) and release.get("html_url"):
            return release
    latest = github_api_json(f"/repos/{repo}/releases/latest")
    if isinstance(latest, dict) and latest.get("html_url"):
        latest_tag = str(latest.get("tag_name", ""))
        if latest_tag in candidates:
            return latest
    return None


def find_tag_url(repo: str, candidates: list[str]) -> tuple[str, str] | None:
    tags = github_api_json(f"/repos/{repo}/tags?per_page=100")
    if not isinstance(tags, list):
        return None
    for tag in tags:
        name = str(tag.get("name", ""))
        if name in candidates:
            return name, f"https://github.com/{repo}/tree/{urllib.parse.quote(name, safe='')}"
    return None


def summarize_release_body(body: str, max_lines: int = 6) -> list[str]:
    lines: list[str] = []
    in_comment = False
    in_fence = False
    for raw_line in body.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        if line.startswith(("```", "~~~")):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if line.startswith("<!--"):
            in_comment = not line.endswith("-->")
            continue
        if in_comment:
            if line.endswith("-->"):
                in_comment = False
            continue
        if line.startswith("#"):
            continue
        line = re.sub(r"^[-*]\s+", "", line)
        line = re.sub(r"^\d+[.)]\s+", "", line)
        line = re.sub(r"\s+", " ", line).strip()
        if not line or line in {"---", "***"}:
            continue
        lines.append(textwrap.shorten(line, width=180, placeholder="..."))
        if len(lines) >= max_lines:
            break
    return lines


def build_changelog_entry(update: AddonUpdate, wrapper_version: str, upstream: str, image_tag: str) -> list[str]:
    repo_url = f"https://github.com/{update.upstream_repo}" if update.upstream_repo else None
    if update.built_image:
        lines = [
            f"## {wrapper_version}",
            "",
            f"- Publish add-on image [{update.image}:{wrapper_version}]({image_url(update)}).",
        ]
    else:
        lines = [
            f"## {wrapper_version}",
            "",
            f"- Sync upstream image [{update.image}:{image_tag}]({image_url(update)}).",
        ]
    if repo_url:
        lines.append(f"- Upstream project: [{update.upstream_repo}]({repo_url}).")
        if update.track_commit:
            commit = github_api_json(f"/repos/{update.upstream_repo}/commits/{image_tag}")
            if isinstance(commit, dict) and commit.get("html_url"):
                message = str(((commit.get("commit") or {}).get("message") or image_tag)).splitlines()[0]
                lines.append(f"- Upstream commit: [{message}]({commit['html_url']}).")
            else:
                lines.append(
                    f"- Upstream commit: [{image_tag}]({repo_url}/commit/{image_tag})."
                )
        else:
            candidates = version_candidates(image_tag, upstream, update.release_prefix)
            release = find_release(update.upstream_repo, candidates)
            if release:
                tag_name = str(release.get("tag_name") or image_tag)
                release_name = str(release.get("name") or tag_name)
                lines.append(f"- Upstream release: [{release_name}]({release['html_url']}).")
                summary = summarize_release_body(str(release.get("body") or ""))
                if summary:
                    lines.append("- Upstream changelog summary:")
                    lines.extend(f"  - {item}" for item in summary)
            else:
                tag = find_tag_url(update.upstream_repo, candidates)
                if tag:
                    tag_name, tag_url = tag
                    lines.append(f"- Upstream tag: [{tag_name}]({tag_url}).")
                else:
                    lines.append("- Upstream release notes were not published or could not be resolved for this image tag.")
    return lines + [""]


def current_addon_version(config_text: str) -> str:
    match = re.search(r'version: "([^"]+)"', config_text)
    return match.group(1) if match else ""


def read_env_file(path: Path) -> dict[str, str]:
    values: dict[str, str] = {}
    if not path.is_file():
        return values
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        values[key.strip()] = value.strip()
    return values


def write_env_file(path: Path, values: list[tuple[str, str]]) -> bool:
    text = "\n".join(f"{key}={value}" for key, value in values) + "\n"
    if path.is_file() and path.read_text(encoding="utf-8") == text:
        return False
    path.write_text(text, encoding="utf-8")
    return True


def normalize_wrapper_base_version(upstream: str) -> str:
    base_version = upstream.split("-", 1)[0]
    if base_version.startswith("v"):
        base_version = base_version[1:]
    partial = re.match(r"^(\d+)\.(\d+)$", base_version)
    if partial:
        return f"{partial.group(1)}.{partial.group(2)}.0"
    return base_version


def next_wrapper_version(current_version: str, upstream: str, bump_wrapper: bool) -> str:
    base_version = normalize_wrapper_base_version(upstream)
    current_base, current_suffix = (current_version.split("-", 1) + [None])[:2] if current_version else ("", None)
    current_suffix_num = int(current_suffix) if current_suffix and current_suffix.isdigit() else None
    if base_version == current_base:
        if bump_wrapper:
            return f"{base_version}-{(current_suffix_num or 0) + 1}"
        return current_version or f"{base_version}-1"
    return f"{base_version}-1"


def main() -> None:
    bump_wrapper = os.environ.get("BUMP_WRAPPER", "false").lower() == "true"
    changed = False

    for update in UPDATES:
        upstream = os.environ.get(update.version_env, "").strip()
        image_tag = os.environ.get(update.tag_env, "").strip()
        if not upstream or not image_tag:
            continue

        config_file = Path(update.slug) / "config.yaml"
        build_file = Path(update.slug) / "build.yaml"
        changelog_file = Path(update.slug) / "CHANGELOG.md"
        upstream_env_file = Path(update.slug) / update.upstream_file if update.upstream_file else None
        upstream_env = read_env_file(upstream_env_file) if upstream_env_file else {}

        config_text = config_file.read_text(encoding="utf-8")
        commit_changed = (
            update.track_commit
            and bool(upstream_env.get("UPSTREAM_REF"))
            and upstream_env.get("UPSTREAM_REF") != image_tag
        )
        wrapper_version = next_wrapper_version(
            current_addon_version(config_text),
            upstream,
            bump_wrapper or commit_changed,
        )

        if build_file.is_file():
            build_text = build_file.read_text(encoding="utf-8")
            build_tag = wrapper_version if update.built_image else image_tag
            new_build = re.sub(rf"{re.escape(update.image)}:[^\n]+", f"{update.image}:{build_tag}", build_text)
            if new_build != build_text:
                build_file.write_text(new_build, encoding="utf-8")
                changed = True

        new_config = re.sub(r'version: "[^"]+"', f'version: "{wrapper_version}"', config_text, count=1)
        if new_config != config_text:
            config_file.write_text(new_config, encoding="utf-8")
            changed = True

        if upstream_env_file is not None and update.upstream_repo:
            values = [("UPSTREAM_REPO", update.upstream_repo)]
            values.append(("UPSTREAM_VERSION", upstream))
            if update.track_commit:
                values.append(("UPSTREAM_REF", image_tag))
            else:
                values.append(("UPSTREAM_TAG", image_tag))
            if write_env_file(upstream_env_file, values):
                changed = True

        changelog_text = changelog_file.read_text(encoding="utf-8")
        heading = f"## {wrapper_version}"
        if heading not in changelog_text:
            entry = build_changelog_entry(update, wrapper_version, upstream, image_tag)
            lines = changelog_text.splitlines()
            remaining = lines[1:]
            while remaining and not remaining[0]:
                remaining.pop(0)
            changelog_file.write_text(
                "\n".join(lines[:1] + [""] + entry + remaining).rstrip() + "\n",
                encoding="utf-8",
            )
            changed = True

    github_output = os.environ.get("GITHUB_OUTPUT")
    if github_output:
        with Path(github_output).open("a", encoding="utf-8") as output:
            output.write(f"changed={str(changed).lower()}\n")
    else:
        print(f"changed={str(changed).lower()}")


if __name__ == "__main__":
    main()
