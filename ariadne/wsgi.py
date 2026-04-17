import json
from collections.abc import Callable
from inspect import isawaitable
from typing import Any, cast
from urllib.parse import parse_qsl

from graphql import (
    ExecutionContext,
    GraphQLError,
    GraphQLSchema,
    MiddlewareManager,
)

from .constants import (
    CONTENT_TYPE_JSON,
    CONTENT_TYPE_TEXT_HTML,
    CONTENT_TYPE_TEXT_PLAIN,
    DATA_TYPE_JSON,
    DATA_TYPE_MULTIPART,
    HttpStatusResponse,
)
from .exceptions import HttpBadRequestError, HttpError
from .explorer import Explorer, ExplorerGraphiQL
from .file_uploads import combine_multipart_data
from .format_error import format_error
from .graphql import graphql_sync
from .types import (
    ContextValue,
    ErrorFormatter,
    ExtensionList,
    GraphQLResult,
    MiddlewareList,
    QueryParser,
    QueryValidator,
    RootValue,
    ValidationRules,
)

try:
    from python_multipart import parse_form  # type: ignore[import-untyped]
except ImportError:

    def parse_form(*_args, **_kwargs):
        pass


__all__ = ["FormData", "GraphQL", "GraphQLMiddleware"]

Extensions = Callable[[Any, ContextValue | None], ExtensionList] | ExtensionList

Middlewares = Callable[[Any, ContextValue | None], MiddlewareList] | MiddlewareList


class GraphQL:
    """WSGI application implementing the GraphQL server."""

    def __init__(
        self,
        schema: GraphQLSchema,
        *,
        context_value: ContextValue | None = None,
        root_value: RootValue | None = None,
        query_parser: QueryParser | None = None,
        query_validator: QueryValidator | None = None,
        validation_rules: ValidationRules | None = None,
        debug: bool = False,
        introspection: bool = True,
        explorer: Explorer | None = None,
        logger: str | None = None,
        error_formatter: ErrorFormatter = format_error,
        execute_get_queries: bool = False,
        extensions: Extensions | None = None,
        middleware: Middlewares | None = None,
        middleware_manager_class: type[MiddlewareManager] | None = None,
        execution_context_class: type[ExecutionContext] | None = None,
    ) -> None:
        """Initializes the WSGI app.

        # Required arguments

        `schema`: an instance of GraphQL schema to execute queries against.

        # Optional arguments

        `context_value`: a `ContextValue` to use by this server for context.
        Defaults to `{"request": request}` dictionary where `request` is
        an WSGI environment dictionary.

        `root_value`: a `RootValue` to use by this server for root value.
        Defaults to `None`.

        `query_parser`: a `QueryParser` to use by this server. Defaults to
        `graphql.parse`.

        `query_validator`: a `QueryValidator` to use by this server. Defaults to
        `graphql.validate`.

        `validation_rules`: a `ValidationRules` list or callable returning a
        list of extra validation rules server should use to validate the
        GraphQL queries. Defaults to `None`.

        `debug`: a `bool` controlling in server should run in debug mode or
        not. Controls details included in error data returned to clients.
        Defaults to `False`.

        `introspection`: a `bool` controlling if server should allow the
        GraphQL introspection queries. If `False`, introspection queries will
        fail to pass the validation. Defaults to `True`.

        `explorer`: an instance of `Explorer` subclass to use when the server
        receives an HTTP GET request. If not set, default GraphQL explorer
        for your version of Ariadne is used.

        `logger`: a `str` with name of logger or logger instance server
        instance should use for logging errors. If not set, a logger named
        `ariadne` is used.

        `error_formatter`: an `ErrorFormatter` this server should use to format
        GraphQL errors returned to clients. If not set, default formatter
        implemented by Ariadne is used.

        `execute_get_queries`: a `bool` that controls if `query` operations
        sent using the `GET` method should be executed. Defaults to `False`.

        `extensions`: an `Extensions` list or callable returning a
        list of extensions server should use during query execution. Defaults
        to no extensions.

        `middleware`: a `Middlewares` list or callable returning a list of
        middlewares server should use during query execution. Defaults to no
        middlewares.

        `middleware_manager_class`: a `MiddlewareManager` type or subclass to
        use for combining provided middlewares into single wrapper for resolvers
        by the server. Defaults to `graphql.MiddlewareManager`. Is only used
        if `extensions` or `middleware` options are set.

        `execution_context_class`: custom `ExecutionContext` type to use by
        this server to execute the GraphQL queries. Defaults to standard
        context type implemented by the `graphql`.
        """

        self.context_value = context_value
        self.root_value = root_value
        self.query_parser = query_parser
        self.query_validator = query_validator
        self.validation_rules = validation_rules
        self.debug = debug
        self.introspection = introspection
        self.logger = logger
        self.error_formatter = error_formatter
        self.execute_get_queries = execute_get_queries
        self.extensions = extensions
        self.middleware = middleware
        self.middleware_manager_class = middleware_manager_class or MiddlewareManager
        self.execution_context_class = execution_context_class
        self.schema = schema

        if explorer:
            self.explorer = explorer
        else:
            self.explorer = ExplorerGraphiQL()

    def __call__(self, environ: dict, start_response: Callable) -> list[bytes]:
        """An entrypoint to the WSGI application.

        Returns list of bytes with response body.

        # Required arguments

        `environ`: a WSGI environment dictionary.

        `start_response`: a callable used to begin new HTTP response.

        Details about the arguments and their usage are described in PEP 3333:

        https://peps.python.org/pep-3333/
        """
        try:
            return self.handle_request(environ, start_response)
        except GraphQLError as error:
            return self.handle_graphql_error(error, start_response)
        except HttpError as error:
            return self.handle_http_error(error, start_response)

    def handle_graphql_error(
        self, error: GraphQLError, start_response: Callable
    ) -> list[bytes]:
        """Handles a `GraphQLError` raised from `handle_request` and returns an
        error response to the client.

        Returns list of bytes with response body.

        # Required arguments

        `error`: a `GraphQLError` instance.

        `start_response`: a callable used to begin new HTTP response.
        """
        pass

    def handle_http_error(
        self, error: HttpError, start_response: Callable
    ) -> list[bytes]:
        """Handles a `HttpError` raised from `handle_request` and returns an
        error response to the client.

        Returns list of bytes with response body.

        # Required arguments

        `error`: a `HttpError` instance.

        `start_response`: a callable used to begin new HTTP response.
        """
        pass

    def handle_request(self, environ: dict, start_response: Callable) -> list[bytes]:
        """Handles WSGI HTTP request and returns a a response to the client.

        Returns list of bytes with response body.

        # Required arguments

        `environ`: a WSGI environment dictionary.

        `start_response`: a callable used to begin new HTTP response.
        """
        pass

    def handle_get(self, environ: dict, start_response) -> list[bytes]:
        """Handles WSGI HTTP GET request and returns a response to the client.

        Returns list of bytes with response body.

        # Required arguments

        `environ`: a WSGI environment dictionary.

        `start_response`: a callable used to begin new HTTP response.
        """
        pass

    def handle_get_query(
        self, environ: dict, start_response, query_params: dict
    ) -> list[bytes]:
        pass

    def extract_data_from_get(self, query_params: dict) -> dict:
        """Extracts GraphQL data from GET request's querystring.

        Returns a `dict` with GraphQL query data that was not yet validated.

        # Required arguments

        `query_params`: a `dict` with parsed query string.
        """
        pass

    def handle_get_explorer(self, environ: dict, start_response) -> list[bytes]:
        """Handles WSGI HTTP GET explorer request and returns a response to the client.

        Returns list of bytes with response body.

        # Required arguments

        `environ`: a WSGI environment dictionary.

        `start_response`: a callable used to begin new HTTP response.
        """
        pass

    def handle_post(self, environ: dict, start_response: Callable) -> list[bytes]:
        """Handles WSGI HTTP POST request and returns a a response to the client.

        Returns list of bytes with response body.

        # Required arguments

        `environ`: a WSGI environment dictionary.

        `start_response`: a callable used to begin new HTTP response.
        """
        pass

    def get_request_data(self, environ: dict) -> Any:
        """Extracts GraphQL request data from request.

        Returns GraphQL query data that was not yet validated.

        # Required arguments

        `environ`: a WSGI environment dictionary.
        """
        pass

    def extract_data_from_json_request(self, environ: dict) -> Any:
        """Extracts GraphQL data from JSON request.

        Returns GraphQL query data that was not yet validated.

        # Required arguments

        `environ`: a WSGI environment dictionary.
        """
        pass

    def get_request_content_length(self, environ: dict) -> int:
        """Validates and returns value from `Content-length` header.

        Returns an `int` with content length.

        Raises a `HttpBadRequestError` error if `Content-length` header is
        missing or invalid.

        # Required arguments

        `environ`: a WSGI environment dictionary.
        """
        pass

    def get_request_body(self, environ: dict, content_length: int) -> bytes:
        """Returns request's body.

        Returns `bytes` with request body of specified length.

        Raises a `HttpBadRequestError` error if request body is empty.

        # Required arguments

        `environ`: a WSGI environment dictionary.

        `content_length`: an `int` with content length.
        """
        pass

    def extract_data_from_multipart_request(self, environ: dict) -> Any:
        """Extracts GraphQL data from `multipart/form-data` request.

        Returns an unvalidated `dict` with GraphQL query data.

        # Required arguments

        `environ`: a WSGI environment dictionary.
        """
        pass

    def execute_query(self, environ: dict, data: Any) -> GraphQLResult:
        """Executes GraphQL query and returns its result.

        Returns a `GraphQLResult`, a two items long `tuple` with `bool` for
        success and JSON-serializable `data` to return to client.

        # Required arguments

        `environ`: a WSGI environment dictionary.

        `data`: a GraphQL data.
        """
        pass

    def get_context_for_request(self, environ: dict, data: Any) -> ContextValue | None:
        """Returns GraphQL context value for HTTP request.

        Default `ContextValue` for WSGI application is a `dict` with single
        `request` key that contains WSGI environment dictionary.

        # Required arguments

        `environ`: a WSGI environment dictionary.

        `data`: a GraphQL data.
        """
        pass

    def get_extensions_for_request(
        self, environ: dict, context: ContextValue | None
    ) -> ExtensionList:
        """Returns extensions to use when handling the GraphQL request.

        Returns `ExtensionList`, a list of extensions to use or `None`.

        # Required arguments

        `environ`: a WSGI environment dictionary.

        `context`: a `ContextValue` for this request.
        """
        pass

    def get_middleware_for_request(
        self, environ: dict, context: ContextValue | None
    ) -> MiddlewareList | None:
        """Returns GraphQL middlewares to use when handling the GraphQL request.

        Returns `MiddlewareList`, a list of middlewares to use or `None`.

        # Required arguments

        `environ`: a WSGI environment dictionary.

        `context`: a `ContextValue` for this request.
        """
        pass

    def return_response_from_result(
        self, start_response: Callable, result: GraphQLResult
    ) -> list[bytes]:
        """Returns WSGI response from GraphQL result.

        Returns a list of bytes with response body.

        # Required arguments

        `start_response`: a WSGI callable that initiates new response.

        `result`: a `GraphQLResult` for this request.
        """
        pass

    def handle_not_allowed_method(
        self, environ: dict, start_response: Callable
    ) -> list[bytes]:
        """Handles request for unsupported HTTP method.

        Returns 200 response for `OPTIONS` request and 405 response for other
        methods. All responses have empty body.

        # Required arguments

        `environ`: a WSGI environment dictionary.

        `start_response`: a WSGI callable that initiates new response.
        """
        pass


class GraphQLMiddleware:
    """Simple WSGI middleware routing requests to either app or GraphQL."""

    def __init__(
        self, app: Callable, graphql_app: Callable, path: str = "/graphql/"
    ) -> None:
        """Initializes the WSGI middleware.

        Returns response from either application or GraphQL application

        # Required arguments

        `app`: a WSGI application to route the request to if its path doesn't
        match the `path` option.

        `graphql_app`: a WSGI application to route the request to if its path
        matches the `path` option.

        # Optional arguments

        `path`: a `str` with a path to the GraphQL application. Defaults to
        `/graphql/`.
        """
        self.app = app
        self.path = path
        self.graphql_app = graphql_app

        if not callable(app):
            raise TypeError("app must be a callable WSGI application")

        if not path:
            raise ValueError("path can't be empty")

        if path == "/":
            raise ValueError(
                "WSGI middleware can't use root path together with application callable"
            )

    def __call__(self, environ: dict, start_response: Callable) -> list[bytes]:
        """An entrypoint to the WSGI middleware.

        Returns list of bytes with response body.

        # Required arguments

        `environ`: a WSGI environment dictionary.

        `start_response`: a callable used to start new HTTP response.
        """
        if not environ["PATH_INFO"].startswith(self.path):
            return self.app(environ, start_response)
        return self.graphql_app(environ, start_response)


def parse_query_string(environ: dict) -> dict | None:
    pass


def parse_multipart_request(environ: dict) -> "FormData":
    pass


class FormData:
    """Feature-limited alternative of deprecated `cgi` standard package.

    Holds the data from `multipart/form-data` request.

    # Attributes

    `charset`: a string with charset extracted from `Content-type` header.
    Defaults to `latin-1`.

    `fields`: an `dict` with form's fields names and values.

    `files`: an `dict` with form's files names and values.
    """

    charset: str
    fields: dict[str, Any]
    files: dict[str, Any]

    def __init__(self, content_type: str | None):
        """Initializes form data instance.

        # Optional arguments

        `content_type`: a string with content type header's value. If not
        provided, `latin-1` is used for content encoding.
        """
        self.encoding = self.parse_charset(content_type) or "latin-1"
        self.fields = {}
        self.files = {}

    def parse_charset(self, content_type: str | None) -> str | None:
        """Parses charset from `Content-type` header

        Returns none if `content_type` is not provided, empty or missing the
        `charset=` declaration.

        # Optional arguments

        `content_type`: a string with content type header's value.
        """
        pass

    def on_field(self, field):
        """Callback for HTTP request parser to provide field data.

        Field name and value is decoded using the encoding stored in `encoding`
        attribute and stored in `fields` attribute.
        """
        pass

    def on_file(self, file):
        """Callback for HTTP request parser to provide file data.

        File's field name is decoded using the encoding stored in `encoding`
        attribute and stored in `files` attribute.
        """
        pass

    def getvalue(self, field_name: str) -> str:
        """Get form field's value.

        Returns field's value or empty string if field didn't exist.

        # Required arguments

        `field_name`: a `str` with name of form field to return the value for.
        """
        pass
