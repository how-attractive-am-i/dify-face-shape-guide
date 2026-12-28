from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from tools.guide import ideas


class StyleIdeasTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage]:
        p = tool_parameters
        yield self.create_json_message(ideas(p["shape"], p.get("cuts_for") or "both"))
