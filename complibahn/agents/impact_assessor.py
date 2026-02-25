"""impact_assessor agent."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from bahn.agents.base import BaseAgent


class Impact_assessorAgent(BaseAgent):
    name = "impact_assessor"
    prompt_file = "impact_assessor.txt"
    prompts_dir = Path(__file__).parent.parent / "prompts"

    def run(self, run_id: str, **kwargs: Any) -> Any:
        """Execute impact_assessor agent task."""
        raise NotImplementedError("TODO: implement impact_assessor agent logic")
