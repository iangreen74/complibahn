"""document_store connector."""

from __future__ import annotations

from typing import Any

from bahn.connectors.base import BaseConnector


class Document_storeConnector(BaseConnector):
    name = "document_store"

    def pull(self, query: Any = None) -> Any:
        raise NotImplementedError("TODO: implement document_store pull")

    def push(self, content: Any) -> Any:
        raise NotImplementedError("TODO: implement document_store push")
