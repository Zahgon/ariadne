from reprlib import repr
from traceback import format_exception
from typing import cast

from graphql import GraphQLError

from .utils import unwrap_graphql_error


def format_error(error: GraphQLError, debug: bool = False) -> dict:
    """Format the GraphQL error into JSON serializable format.

    If `debug` is set to `True`, error's JSON will also include the `extensions`
    key with `exception` object containing error's `context` and `stacktrace`.

    Returns a JSON-serializable `dict` with error representation.

    # Required arguments

    `error`: an `GraphQLError` to convert into JSON serializable format.

    # Optional arguments

    `debug`: a `bool` that controls if debug data should be included in
    result `dict`. Defaults to `False`.
    """
    pass


def get_error_extension(error: GraphQLError) -> dict | None:
    """Get a JSON-serializable `dict` containing error's stacktrace and context.

    Returns a JSON-serializable `dict` with `stacktrace` and `context` to include
    under error's `extensions` key in JSON response. Returns `None` if `error`
    has no stacktrace or wraps no exception.

    # Required arguments

    `error`: an `GraphQLError` to return context and stacktrace for.
    """
    pass


def get_formatted_error_traceback(error: Exception) -> list[str]:
    """Get JSON-serializable stacktrace from `Exception`.

    Returns a list of strings, with every item being a separate line
    from the stacktrace.

    This approach produces better results in GraphQL explorers, which display every
    line under previous one but not always format linebreak characters for blocks
    of text.

    # Required arguments

    `error`: an `Exception` to return formatted stacktrace for.
    """
    pass


def get_formatted_error_context(error: Exception) -> dict | None:
    """Get JSON-serializable context from `Exception`.

    Returns a `dict` of strings, with every key being value name and value
    being `repr()` of it's Python value. Returns `None` if context is not
    available.

    # Required arguments

    `error`: an `Exception` to return formatted context for.
    """
    pass
