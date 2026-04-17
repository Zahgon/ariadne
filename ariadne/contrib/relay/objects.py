from collections.abc import Awaitable
from inspect import iscoroutinefunction
from typing import cast

from graphql import GraphQLNamedType
from graphql.pyutils import is_awaitable
from graphql.type import GraphQLSchema

from ariadne import InterfaceType, ObjectType
from ariadne.contrib.relay import RelayConnection
from ariadne.contrib.relay.arguments import (
    ConnectionArguments,
    ConnectionArgumentsTypeUnion,
)
from ariadne.contrib.relay.types import (
    ConnectionResolver,
    GlobalIDDecoder,
)
from ariadne.contrib.relay.utils import decode_global_id
from ariadne.types import Resolver
from ariadne.utils import is_async_callable, type_get_extension, type_set_extension


class RelayObjectType(ObjectType):
    _node_resolver: Resolver | None = None

    def __init__(
        self,
        name: str,
        connection_arguments_class: ConnectionArgumentsTypeUnion = ConnectionArguments,
    ) -> None:
        super().__init__(name)
        self.connection_arguments_class = connection_arguments_class

    def resolve_wrapper(self, resolver: ConnectionResolver):
        pass

    def connection(self, name: str):
        pass

    def node_resolver(self, resolver: Resolver):
        pass

    def bind_to_schema(self, schema: GraphQLSchema) -> None:
        pass


class RelayNodeInterfaceType(InterfaceType):
    def __init__(
        self,
        type_resolver: Resolver | None = None,
    ) -> None:
        super().__init__("Node", type_resolver)


class RelayQueryType(RelayObjectType):
    def __init__(
        self,
        node: RelayNodeInterfaceType | None = None,
        global_id_decoder: GlobalIDDecoder = decode_global_id,
        id_field: str = "id",
    ) -> None:
        super().__init__("Query")
        if node is None:
            node = RelayNodeInterfaceType()
        self.node = node
        self.set_field("node", self.resolve_node)
        self.global_id_decoder = global_id_decoder
        self.id_field = id_field

    @property
    def bindables(self) -> tuple["RelayQueryType", "RelayNodeInterfaceType"]:
        pass

    def get_node_resolver(self, type_name, schema: GraphQLSchema) -> Resolver:
        pass

    def resolve_node(self, obj, info, *args, **kwargs):
        pass
