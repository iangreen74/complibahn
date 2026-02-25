"""audit_preparer agent."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from bahn.agents.base import BaseAgent


class Audit_preparerAgent(BaseAgent):
    name = "audit_preparer"
    prompt_file = "audit_preparer.txt"
    prompts_dir = Path(__file__).parent.parent / "prompts"

    def run(self, run_id: str, **kwargs: Any) -> Any:
        """Execute audit_preparer agent task."""
        raise NotImplementedError("TODO: implement audit_preparer agent logic")
