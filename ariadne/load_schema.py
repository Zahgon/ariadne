import os
from collections.abc import Generator
from pathlib import Path

from graphql import parse
from graphql.error import GraphQLSyntaxError

from .exceptions import GraphQLFileSyntaxError


def load_schema_from_path(path: str | os.PathLike) -> str:
    """Load schema definition in Schema Definition Language from file or directory.

    If `path` argument points to a file, this file's contents are read, validated
    and returned as `str`. If its a directory, its walked recursively and every
    file with `.graphql`, `.graphqls` or `.gql` extension is read and validated,
    and all files are then concatenated into single `str` that is then returned.

    Returns a `str` with schema definition that was already validated to be valid
    GraphQL SDL. Raises `GraphQLFileSyntaxError` is any of loaded files fails to
    parse.

    # Required arguments

    `path`: a `str` or `PathLike` object pointing to either file or directory
    with files to load.
    """
    pass


def walk_graphql_files(path: str | os.PathLike) -> Generator[str, None, None]:
    pass


def read_graphql_file(path: str | os.PathLike) -> str:
    pass
