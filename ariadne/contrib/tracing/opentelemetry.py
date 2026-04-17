from collections.abc import Callable
from functools import partial
from inspect import iscoroutinefunction
from typing import Any

from graphql import GraphQLResolveInfo
from graphql.pyutils import is_awaitable
from opentelemetry.trace import (  # type: ignore[import-untyped]
    Context,
    Span,
    Tracer,
    get_tracer,
    set_span_in_context,
)

from ...types import ContextValue, Extension, Resolver
from .utils import copy_args_for_tracing, format_path, should_trace

ArgFilter = Callable[[dict[str, Any], GraphQLResolveInfo], dict[str, Any]]
RootSpanName = str | Callable[[ContextValue], str]

DEFAULT_OPERATION_NAME = "GraphQL Operation"


class OpenTelemetryExtension(Extension):
    _arg_filter: ArgFilter | None
    _root_context: Context | None
    _root_span: Span
    _root_span_name: RootSpanName | None
    _tracer: Tracer

    def __init__(
        self,
        *,
        tracer: Tracer | None = None,
        arg_filter: ArgFilter | None = None,
        root_context: Context | None = None,
        root_span_name: RootSpanName | None = None,
    ) -> None:
        if tracer:
            self._tracer = tracer
        else:
            self._tracer = get_tracer("ariadne")

        self._arg_filter = arg_filter
        self._root_context = root_context
        self._root_span_name = root_span_name

    def request_started(self, context: ContextValue):
        pass

    def request_finished(self, context: ContextValue):
        pass

    def resolve(
        self, next_: Resolver, obj: Any, info: GraphQLResolveInfo, **kwargs
    ) -> Any:
        pass

    async def resolve_async(
        self, span: Span, next_: Resolver, obj: Any, info: GraphQLResolveInfo, **kwargs
    ) -> Any:
        pass

    def resolve_sync(
        self, span: Span, next_: Resolver, obj: Any, info: GraphQLResolveInfo, **kwargs
    ) -> Any:
        pass

    def filter_resolver_args(
        self, args: dict[str, Any], info: GraphQLResolveInfo
    ) -> dict[str, Any]:
        pass


def opentelemetry_extension(
    *,
    tracer: Tracer | None = None,
    arg_filter: ArgFilter | None = None,
    root_context: Context | None = None,
    root_span_name: RootSpanName | None = None,
):
    pass
