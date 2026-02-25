"""notification connector."""

from __future__ import annotations

from typing import Any

from bahn.connectors.base import BaseConnector


class NotificationConnector(BaseConnector):
    name = "notification"

    def pull(self, query: Any = None) -> Any:
        raise NotImplementedError("TODO: implement notification pull")

    def push(self, content: Any) -> Any:
        raise NotImplementedError("TODO: implement notification push")
