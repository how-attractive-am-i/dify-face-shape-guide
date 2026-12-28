from typing import Any

from dify_plugin import ToolProvider


class FaceShapeGuideProvider(ToolProvider):
    def _validate_credentials(self, credentials: dict[str, Any]) -> None:
        """The plugin needs no key: all its data is in the package."""
