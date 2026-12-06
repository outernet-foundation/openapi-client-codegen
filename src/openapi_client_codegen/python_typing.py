from pathlib import Path

_TYPED_FIELDS = (
    ("        status=None, \n", "        status: int | None = None, \n"),
    ("        body: Optional[str] = None,\n", "        body: str | None = None,\n"),
    ("        self.status = status\n", "        self.status: int | None = status\n"),
    ("        self.body = body\n", "        self.body: str | None = body\n"),
)


def type_api_exception_fields(package_dir: Path) -> None:
    # Read the generated exceptions module
    exceptions_path = package_dir / "exceptions.py"
    source = exceptions_path.read_text(encoding="utf-8")

    # Type each ApiException field, refusing a template the pass no longer recognizes
    for untyped_field, typed_field in _TYPED_FIELDS:
        if source.count(untyped_field) != 1:
            raise ValueError(f"expected exactly one {untyped_field!r} fragment in {exceptions_path}")
        source = source.replace(untyped_field, typed_field)

    # Write the typed module back
    exceptions_path.write_text(source, encoding="utf-8")
