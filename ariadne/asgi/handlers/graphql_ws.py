import asyncio
from collections.abc import AsyncGenerator
from inspect import isawaitable
from typing import Any, cast

from graphql import DocumentNode, GraphQLError
from graphql.language import OperationType
from starlette.types import Receive, Scope, Send
from starlette.websockets import WebSocket, WebSocketDisconnect, WebSocketState

from ...exceptions import WebSocketConnectionError
from ...graphql import parse_query, subscribe, validate_data
from ...logger import log_error
from ...types import (
    Operation,
)
from ...utils import get_operation_type
from .base import GraphQLWebsocketHandlerBase

# Note: Confusingly, the subscriptions-transport-ws library
# calls its WebSocket subprotocol graphql-ws,
# and the graphql-ws library calls its subprotocol graphql-transport-ws!


class GraphQLWSHandler(GraphQLWebsocketHandlerBase):
    """Implementation of the (older) graphql-ws subprotocol from the
    subscriptions-transport-ws library.

    For more details see it's GH page:

    https://github.com/apollographql/subscriptions-transport-ws/blob/master/PROTOCOL.md
    """

    keepalive: float | None

    GQL_CONNECTION_INIT = "connection_init"  # Client -> Server
    GQL_CONNECTION_ACK = "connection_ack"  # Server -> Client
    GQL_CONNECTION_ERROR = "connection_error"  # Server -> Client

    # NOTE: The keep alive message type does not follow the standard due to connection optimizations
    GQL_CONNECTION_KEEP_ALIVE = "ka"  # Server -> Client

    GQL_CONNECTION_TERMINATE = "connection_terminate"  # Client -> Server
    GQL_START = "start"  # Client -> Server
    GQL_DATA = "data"  # Server -> Client
    GQL_ERROR = "error"  # Server -> Client
    GQL_COMPLETE = "complete"  # Server -> Client
    GQL_STOP = "stop"  # Client -> Server

    def __init__(
        self,
        *args,
        keepalive: float | None = None,
        **kwargs,
    ) -> None:
        """Initializes the websocket handler.

        # Optional arguments

        `keepalive`: a `float` with time frequency for sending the keep-alive
        messages to clients with open websocket connections. `1.0` is 1 second.
        If set to `None` or `0`, no keep-alive messages are sent.
        Defaults to `None`.
        """

        super().__init__(*args, **kwargs)
        self.keepalive = keepalive

    async def handle(self, scope: Scope, receive: Receive, send: Send):
        """An entrypoint for the GraphQL WebSocket handler.

        This method is called by the Ariadne ASGI GraphQL application to handle
        the websocket connections.

        It creates the `starlette.websockets.WebSocket` instance and calls
        `handle_websocket` method with it.

        # Required arguments

        `scope`: The connection scope information, a dictionary that contains
        at least a type key specifying the protocol that is incoming.

        `receive`: an awaitable callable that will yield a new event dictionary
        when one is available.

        `send`: an awaitable callable taking a single event dictionary as a
        positional argument that will return once the send has been completed
        or the connection has been closed.

        Details about the arguments and their usage are described in the
        ASGI specification:

        https://asgi.readthedocs.io/en/latest/specs/main.html
        """
        pass

    async def handle_websocket(self, websocket: WebSocket):
        """Handle GraphQL the WebSocket connection.

        Is called by the `handle` method and `handle_websocket` method of the
        ASGI GraphQL application.

        # Required arguments:

        `websocket`: the `WebSocket` instance from Starlette or FastAPI.
        """
        pass

    async def handle_websocket_message(
        self,
        websocket: WebSocket,
        message: dict,
        operations: dict[str, Operation],
    ):
        """Handles new message from websocket connection.

        # Required arguments

        `websocket`: the `WebSocket` instance from Starlette or FastAPI.

        `message`: a `dict` with message payload.

        `operations`: a `dict` with currently active GraphQL operations.
        """
        pass

    async def process_single_message(
        self,
        websocket: WebSocket,
        data: Any,
        operation_id: str,
        operations: dict[str, Operation],
    ) -> None:
        """Processes websocket message containing new GraphQL operation.

        # Required arguments

        `websocket`: the `WebSocket` instance from Starlette or FastAPI.

        `data`: a `dict` with message's payload.

        `operation_id`: a `str` with an ID of new operation.

        `operations`: a `dict` with currently active GraphQL operations.
        """
        pass

    async def handle_websocket_connection_init_message(
        self, websocket: WebSocket, message: dict
    ):
        """Handles `connection_init` websocket message.

        Initializes new websocket instance.

        # Required arguments

        `websocket`: the `WebSocket` instance from Starlette or FastAPI.

        `message`: a `dict` with message's payload.
        """
        pass

    async def handle_websocket_connection_terminate_message(
        self,
        websocket: WebSocket,
    ):
        """Handles `terminate` websocket message.

        Closes open websocket connection.

        # Required arguments

        `websocket`: the `WebSocket` instance from Starlette or FastAPI.
        """
        pass

    async def keep_websocket_alive(self, websocket: WebSocket):
        pass

    async def start_websocket_operation(
        self,
        websocket: WebSocket,
        data: Any,
        context_value: Any,
        query_document: DocumentNode,
        operation_id: str,
        operations: dict[str, Operation],
    ):
        pass

    async def stop_websocket_operation(
        self,
        websocket: WebSocket,
        operation: Operation,
    ):
        """Stops specified GraphQL operation for given connection.

        # Required arguments

        `websocket`: the `WebSocket` instance from Starlette or FastAPI.

        `operation`: an `Operation` to stop.
        """
        pass

    async def observe_async_results(
        self,
        websocket: WebSocket,
        results: AsyncGenerator,
        operation_id: str,
    ) -> None:
        """Converts results from Ariadne's `subscribe` generator into websocket
        messages it next sends to the client.

        # Required arguments

        `websocket`: the `WebSocket` instance from Starlette or FastAPI.

        `results`: the `AsyncGenerator` returned from Ariadne's
        `subscribe` function.

        `operation_id`: a `str` with id of operation.
        """
        pass
