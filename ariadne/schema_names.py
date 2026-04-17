from collections.abc import Callable

from graphql import (
    GraphQLField,
    GraphQLInputObjectType,
    GraphQLObjectType,
    GraphQLSchema,
)

from .resolvers import resolve_to
from .utils import convert_camel_case_to_snake

"""
A type of a function implementing a strategy for names conversion in schema. 
Passed as an option to `make_executable_schema` and `convert_schema_names` 
functions.

Takes three arguments:

`name`: a `str` with schema name to convert.

`schema`: the GraphQL schema in which names are converted.

`path`: a tuple of `str` representing a path to the schema item which name 
is being converted.

Returns a string with the Python name to use.
"""
SchemaNameConverter = Callable[[str, GraphQLSchema, tuple[str, ...]], str]

GRAPHQL_SPEC_TYPES = (
    "__Directive",
    "__EnumValue",
    "__Field",
    "__InputValue",
    "__Schema",
    "__Type",
)


def convert_schema_names(
    schema: GraphQLSchema,
    name_converter: SchemaNameConverter | None,
) -> None:
    """Set mappings in GraphQL schema from `camelCase` names to `snake_case`.

    This function scans GraphQL schema and:

    If objects field has name in `camelCase` and this field doesn't have a
    resolver already set on it, new resolver is assigned to it that resolves
    it's value from object attribute or dict key named like `snake_case`
    version of field's name.

    If object's field has argument in `camelCase` and this argument doesn't have
    the `out_name` attribute already set, this attribute is populated with
    argument's name converted to `snake_case`

    If input's field has name in `camelCase` and it's `out_name` attribute is
    not already set, this attribute is populated with field's name converted
    to `snake_case`.

    Schema is mutated in place.

    Generally you shouldn't call this function yourself, as its part of
    `make_executable_schema` logic, but its part of public API for other
    libraries to use.

    # Required arguments

    `schema`: a GraphQL schema to update.

    `name_converter`: an `SchemaNameConverter` function to use to convert the
    names from `camelCase` to `snake_case`. If not provided, default one
    based on `convert_camel_case_to_snake` is used.
    """
    pass


def convert_names_in_schema_object(
    name_converter: SchemaNameConverter,
    graphql_object: GraphQLObjectType,
    schema: GraphQLSchema,
) -> None:
    pass


def convert_names_in_schema_args(
    name_converter: SchemaNameConverter,
    graphql_field: GraphQLField,
    schema: GraphQLSchema,
    object_name: str,
    field_name: str,
) -> None:
    pass


def convert_names_in_schema_input(
    name_converter: SchemaNameConverter,
    graphql_input: GraphQLInputObjectType,
    schema: GraphQLSchema,
) -> None:
    pass


def default_schema_name_converter(graphql_name: str, *_) -> str:
    pass
