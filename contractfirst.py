"""contractfirst — the contract diff comes before the implementation edit."""
from __future__ import annotations


def propose_contract(events: list[dict], diff: str) -> None:
    if not diff.strip():
        raise ValueError("contract diff required")
    events.append({"kind": "contract", "diff": diff.strip()})


def implement(events: list[dict], file: str) -> None:
    if not file.strip():
        raise ValueError("file required")
    if not events or events[-1]["kind"] != "contract":
        raise RuntimeError("contract diff required before implementation")
    events.append({"kind": "impl", "file": file.strip()})
