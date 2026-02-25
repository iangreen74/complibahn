"""federal_register connector."""

from __future__ import annotations

from typing import Any

from bahn.connectors.base import BaseConnector


class Federal_registerConnector(BaseConnector):
    name = "federal_register"

    def pull(self, query: Any = None) -> Any:
        raise NotImplementedError("TODO: implement federal_register pull")

    def push(self, content: Any) -> Any:
        raise NotImplementedError("TODO: implement federal_register push")
