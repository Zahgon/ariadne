import os
import re
from typing import cast

from graphql import extend_schema, parse
from graphql.language.ast import ObjectTypeDefinitionNode
from graphql.type import (
    GraphQLObjectType,
    GraphQLSchema,
    GraphQLUnionType,
)

from ...executable_schema import (
    SchemaBindables,
    join_type_defs,
    make_executable_schema,
)
from ...load_schema import load_schema_from_path
from ...schema_names import SchemaNameConverter
from ...schema_visitor import SchemaDirectiveVisitor
from .utils import get_entity_types, purge_schema_directives, resolve_entities

base_federation_service_type_defs = """
    scalar _Any

    type _Service {{
        sdl: String
    }}

    {type_token} Query {{
        _service: _Service!
    }}
"""

federation_entity_type_defs = """
    union _Entity

    extend type Query {
        _entities(representations: [_Any!]!): [_Entity]!
    }
"""


def has_query_type(type_defs: str) -> bool:
    pass


def make_federated_schema(
    type_defs: str | list[str],
    *bindables: SchemaBindables,
    directives: dict[str, type[SchemaDirectiveVisitor]] | None = None,
    convert_names_case: bool | SchemaNameConverter = False,
) -> GraphQLSchema:
    pass
