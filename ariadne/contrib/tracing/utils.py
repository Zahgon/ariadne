import os
from typing import Any

from graphql import GraphQLResolveInfo, ResponsePath
from starlette.datastructures import UploadFile

from ...resolvers import is_default_resolver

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


def format_path(path: ResponsePath):
    pass


def should_trace(info: GraphQLResolveInfo, trace_default_resolver: bool = False):
    pass


def is_introspection_field(info: GraphQLResolveInfo):
    pass


def is_introspection_key(key: str):
    pass
