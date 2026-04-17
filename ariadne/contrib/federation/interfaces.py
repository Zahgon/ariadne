from typing import cast

from graphql import GraphQLNamedType
from graphql.type import GraphQLSchema

from ...interfaces import InterfaceType
from ...types import Resolver
from ...utils import type_get_extension, type_implements_interface, type_set_extension


class FederatedInterfaceType(InterfaceType):
    """Add `__referenceResolver` to interfaces as per apollo-federation."""

    _reference_resolver: Resolver | None = None

    def reference_resolver(self, arg: Resolver | None = None) -> Resolver:
        pass

    def bind_to_schema(self, schema: GraphQLSchema) -> None:
        pass
