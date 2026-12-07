"""Build the content of the main branch into out/.

Copies template/ and generates the agent files for GitHub Copilot, Claude Code, and Codex from team/*.md.
The "Publish main" workflow runs this script on GitHub. To preview locally, use Python 3.11 or later:
    python team/build.py
"""

import json
import re
import shutil
import sys
import tomllib
from pathlib import Path

TEAM = Path(__file__).resolve().parent
ROOT = TEAM.parent
OUT = ROOT / "out"
AGENTS = ["teamlead", "explorer", "architect", "security", "developer", "qa"]
NOTICE = "Generated from team/{id}.md on the source branch. Edit that file, not this one."
INCLUDE = re.compile(r"^<!-- include: ([a-z-]+) -->$", re.MULTILINE)


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8").replace("\r\n", "\n")


def load(agent_id: str) -> tuple[dict, str]:
    text = read(TEAM / f"{agent_id}.md")
    if not text.startswith("+++\n"):
        sys.exit(f"team/{agent_id}.md: the file must start with a +++ metadata block")
    if "\n+++\n" not in text[4:]:
        sys.exit(f"team/{agent_id}.md: the +++ metadata block has no closing +++ line")
    meta_text, body = text[4:].split("\n+++\n", 1)

    def include(match: re.Match) -> str:
        path = TEAM / "shared" / f"{match.group(1)}.md"
        if not path.is_file():
            sys.exit(f"team/{agent_id}.md: team/shared/{path.name} does not exist")
        return read(path).strip()

    body = INCLUDE.sub(include, body)
    return tomllib.loads(meta_text), body.strip() + "\n"


def frontmatter(lines: list[str], body: str) -> str:
    return "---\n" + "\n".join(lines) + "\n---\n\n" + body


def copilot(agent_id: str, meta: dict, body: str) -> str:
    cfg = meta["copilot"]
    lines = [
        "# " + NOTICE.format(id=agent_id),
        f"name: {meta['name']}",
        f"description: {json.dumps(meta['description'])}",
        "target: github-copilot",
    ]
    if not cfg.get("user_invocable", True):
        lines.append("user-invocable: false")
    lines.append("tools: [" + ", ".join(f"'{tool}'" for tool in cfg["tools"]) + "]")
    return frontmatter(lines, body)


def claude(agent_id: str, meta: dict, body: str) -> str:
    cfg = meta["claude"]
    lines = [
        "# " + NOTICE.format(id=agent_id),
        f"name: {meta['name']}",
        f"description: {json.dumps(meta['description'])}",
    ]
    if "tools" in cfg:
        lines.append(f"tools: {cfg['tools']}")
    if "disallowed_tools" in cfg:
        lines.append(f"disallowedTools: {cfg['disallowed_tools']}")
    if "model" in cfg:
        lines.append(f"model: {cfg['model']}")
    return frontmatter(lines, body)


def codex_skill(agent_id: str, meta: dict, body: str) -> str:
    lines = [
        "# " + NOTICE.format(id=agent_id),
        f"name: {agent_id}",
        f"description: {json.dumps(meta['description'])}",
    ]
    return frontmatter(lines, body)


def codex_agent(agent_id: str, meta: dict, body: str) -> str:
    if "'''" in body:
        sys.exit(f"team/{agent_id}.md: the body must not contain ''' (TOML literal string delimiter)")
    lines = [
        "# " + NOTICE.format(id=agent_id),
        f"name = {json.dumps(agent_id)}",
        f"description = {json.dumps(meta['description'])}",
    ]
    if "model" in meta["codex"]:
        lines.append(f"model = {json.dumps(meta['codex']['model'])}")
    for key, value in meta["codex"].get("features", {}).items():
        lines.append(f"features.{key} = {json.dumps(value)}")
    lines.append(f"developer_instructions = '''\n{body}'''")
    text = "\n".join(lines) + "\n"
    tomllib.loads(text)
    return text


def opencode(agent_id: str, meta: dict, body: str) -> str:
    cfg = meta["opencode"]
    lines = [
        "# " + NOTICE.format(id=agent_id),
        f"description: {json.dumps(meta['description'])}",
        f"mode: {cfg['mode']}",
    ]
    permissions = cfg.get("permissions", [])
    if permissions:
        lines.append("permissions:")
        for rule in permissions:
            lines.extend(
                [
                    f"  - action: {rule['action']}",
                    f"    resource: {json.dumps(rule['resource'])}",
                    f"    effect: {rule['effect']}",
                ]
            )
    return frontmatter(lines, body)


def outputs() -> dict[Path, str]:
    files = {}
    for agent_id in AGENTS:
        meta, body = load(agent_id)
        files[OUT / ".github" / "agents" / f"{agent_id}.agent.md"] = copilot(agent_id, meta, body)
        files[OUT / ".claude" / "agents" / f"{meta['name']}.md"] = claude(agent_id, meta, body)
        files[OUT / ".opencode" / "agents" / f"{agent_id}.md"] = opencode(agent_id, meta, body)
        if meta["codex"]["kind"] == "skill":
            files[OUT / ".agents" / "skills" / agent_id / "SKILL.md"] = codex_skill(agent_id, meta, body)
        else:
            files[OUT / ".codex" / "agents" / f"{agent_id}.toml"] = codex_agent(agent_id, meta, body)
    return files


def main() -> None:
    files = outputs()
    shutil.rmtree(OUT, ignore_errors=True)
    shutil.copytree(ROOT / "template", OUT)
    for path, text in files.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
    print(f"Built {OUT.relative_to(ROOT)}/ with {len(files)} generated files.")


if __name__ == "__main__":
    main()
