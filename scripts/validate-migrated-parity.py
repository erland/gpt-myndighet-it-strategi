#!/usr/bin/env python3
"""Verify package-level behavior and contract parity; not a live-host test."""
from pathlib import Path
from zipfile import ZipFile
import json
import yaml

root = Path(__file__).resolve().parents[1]
cfg = yaml.safe_load((root / "gpt-project.yaml").read_text())
version = (root / "VERSION").read_text().strip()
project_id = cfg["project"]["id"]
canonical = (root / cfg["instructions"]["canonical"]).read_bytes().strip()
references = cfg["skills"]["definitions"][0]["references"]
knowledge = [p for p in (root / "knowledge").glob("*.md") if p.name != "KNOWLEDGE.md"]
paths = {
    "chat": ("assistant/instructions.md", "assistant/runtime-contract.json"),
    "claude_project": ("project/instructions.md", "project/runtime-contract.json"),
    "claude_skills": (f"skills/{project_id}/SKILL.md", "runtime-contract.json"),
    "claude_plugin": (f"skills/{project_id}/SKILL.md", "runtime-contract.json"),
    "opencode": ("AGENTS.md", ".opencode/runtime-contract.json"),
    "plugin": (f"skills/{project_id}/SKILL.md", "runtime-contract.json"),
}
baseline = None
for target, (instruction, contract) in paths.items():
    archive = root / "dist" / f"{project_id}-{target.replace('_', '-')}-{version}.zip"
    with ZipFile(archive) as z:
        assert canonical in z.read(instruction), f"{target}: missing full canonical instruction"
        payload = json.loads(z.read(contract))
        assert payload["runtime_id"] == cfg["build_system"]["runtime_targets"][target]["runtime_id"]
        snapshot = {k: payload[k] for k in ("capabilities", "artifacts", "workspace_state", "tools")}
        if baseline is None:
            baseline = snapshot
        assert snapshot == baseline, f"{target}: contract drift"
        assert not snapshot["tools"]["tools"]
        assert snapshot["workspace_state"]["state"]["conversation_fallback"] is False
        for p in knowledge:
            assert any(n.endswith("/" + p.name) and z.read(n) == p.read_bytes() for n in z.namelist()), f"{target}: knowledge missing {p.name}"
        if target != "claude_project":
            for ref in references:
                if target == "chat" and ref.endswith("KNOWLEDGE.md"):
                    # Chat's portable skill projection includes the index when available.
                    continue
                p = root / ref
                assert any(n.endswith("/" + p.name) and z.read(n) == p.read_bytes() for n in z.namelist()), f"{target}: missing resource {ref}"
        assert not any(n.endswith(".py") for n in z.namelist()), f"{target}: unexpected Python runtime script"
        print(f"PASS: {target} canonical instruction, knowledge and contracts")
print("Package-level parity: PASS; host suitability remains unverified.")
