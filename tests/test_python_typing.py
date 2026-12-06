from pathlib import Path

import pytest

from openapi_client_codegen.python_typing import type_api_exception_fields

GENERATED_EXCEPTIONS = (
    "from typing import Any, Optional\n"
    "from typing_extensions import Self\n"
    "\n"
    "\n"
    "class OpenApiException(Exception):\n"
    "    pass\n"
    "\n"
    "\n"
    "class ApiException(OpenApiException):\n"
    "\n"
    "    def __init__(\n"
    "        self, \n"
    "        status=None, \n"
    "        reason=None, \n"
    "        http_resp=None,\n"
    "        *,\n"
    "        body: Optional[str] = None,\n"
    "        data: Optional[Any] = None,\n"
    "    ) -> None:\n"
    "        self.status = status\n"
    "        self.reason = reason\n"
    "        self.body = body\n"
    "        self.data = data\n"
    "        self.headers = None\n"
    "\n"
    "    @classmethod\n"
    "    def from_response(\n"
    "        cls, \n"
    "        *, \n"
    "        http_resp, \n"
    "        body: Optional[str], \n"
    "        data: Optional[Any],\n"
    "    ) -> Self:\n"
    "        raise ApiException(http_resp=http_resp, body=body, data=data)\n"
)


def test_types_the_status_and_body_fields(tmp_path: Path) -> None:
    package_dir = write_generated_exceptions(tmp_path)

    type_api_exception_fields(package_dir)

    typed = (package_dir / "exceptions.py").read_text(encoding="utf-8")
    assert "        status: int | None = None, \n" in typed
    assert "        body: str | None = None,\n" in typed
    assert "        self.status: int | None = status\n" in typed
    assert "        self.body: str | None = body\n" in typed
    assert "        status=None" not in typed
    assert "        body: Optional[str], \n" in typed


def test_refuses_an_unrecognized_template(tmp_path: Path) -> None:
    package_dir = write_generated_exceptions(tmp_path)
    drifted = GENERATED_EXCEPTIONS.replace("        status=None, \n", "")
    (package_dir / "exceptions.py").write_text(drifted, encoding="utf-8")

    with pytest.raises(ValueError, match="status=None"):
        type_api_exception_fields(package_dir)


def write_generated_exceptions(tmp_path: Path) -> Path:
    package_dir = tmp_path / "placeframe_api_client"
    package_dir.mkdir()
    (package_dir / "exceptions.py").write_text(GENERATED_EXCEPTIONS, encoding="utf-8")
    return package_dir
