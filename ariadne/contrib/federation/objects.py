from typing import cast

from graphql import GraphQLNamedType
from graphql.type import GraphQLSchema

from ...objects import ObjectType
from ...types import Resolver
from ...utils import type_set_extension


class FederatedObjectType(ObjectType):
    """Add `__referenceResolver` to objects as per apollo-federation."""

    _reference_resolver: Resolver | None = None

    def reference_resolver(self, arg: Resolver | None = None) -> Resolver:
        pass

    def bind_to_schema(self, schema: GraphQLSchema) -> None:
        pass
