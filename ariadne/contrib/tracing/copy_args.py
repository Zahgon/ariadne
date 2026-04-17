import os
from typing import Any

from starlette.datastructures import UploadFile

try:
    from python_multipart.multipart import File  # type: ignore[import-untyped]
except ImportError:

    class File:
        """Mock upload file used when python-multipart is not installed."""

        file_name: bytes | None = None
        size: int = 0


def copy_args_for_tracing(value: Any) -> Any:
    pass


def repr_upload_file(upload_file: UploadFile | File) -> str:
    pass
