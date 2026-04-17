from collections.abc import Callable
from enum import Enum
from typing import Any

from graphql import (
    GraphQLEnumType,
    GraphQLInputField,
    GraphQLSchema,
)

from .enums_values_visitor import (
    GraphQLASTEnumDefaultValueLocation,
    GraphQLASTEnumsValuesVisitor,
    GraphQLSchemaEnumDefaultValueLocation,
    GraphQLSchemaEnumsValuesVisitor,
)

__all__ = [
    "repair_schema_default_enum_values",
    "validate_schema_default_enum_values",
]


def validate_schema_default_enum_values(schema: GraphQLSchema) -> None:
    """Raises `ValueError` if GraphQL schema has input fields or arguments with
    default values that are undefined enum values.

    # Example schema with invalid field argument

    This schema fails to validate because argument `role` on field `users`
    specifies `REVIEWER` as default value and `REVIEWER` is not a member of
    the `UserRole` enum:

    ```graphql
    type Query {
        users(role: UserRole = REVIEWER): [User!]!
    }

    enum UserRole {
        MEMBER
        MODERATOR
        ADMIN
    }

    type User {
        id: ID!
    }
    ```

    # Example schema with invalid input field

    This schema fails to validate because field `role` on input `UserFilters`
    specifies `REVIEWER` as default value and `REVIEWER` is not a member of
    the `UserRole` enum:

    ```graphql
    type Query {
        users(filter: UserFilters): [User!]!
    }

    input UserFilters {
        name: String
        role: UserRole = REVIEWER
    }

    enum UserRole {
        MEMBER
        MODERATOR
        ADMIN
    }

    type User {
        id: ID!
    }
    ```

    # Example schema with invalid default input field argument

    This schema fails to validate because field `field` on input `ChildInput`
    specifies `INVALID` as default value and `INVALID` is not a member of
    the `Role` enum:

    ```graphql
    type Query {
        field(arg: Input = {field: {field: INVALID}}): String
    }

    input Input {
        field: ChildInput
    }

    input ChildInput {
        field: Role
    }

    enum Role {
        USER
        ADMIN
    }
    ```
    """
    pass


class GraphQLEnumsValuesValidatorVisitor(GraphQLASTEnumsValuesVisitor):
    def visit_ast_enum_default_value(
        self, location: "GraphQLASTEnumDefaultValueLocation"
    ):
        pass


def repair_schema_default_enum_values(schema: GraphQLSchema) -> None:
    """Repairs Python values of default enums embedded in the GraphQL schema.

    Default enum values in the GraphQL schemas are represented as strings with enum
    member names in Python. Assigning custom Python values to members of the
    `GraphQLEnumType` doesn't change those defaults.

    This function walks the GraphQL schema, finds default enum values strings and,
    if this string is a valid GraphQL member name, swaps it out for a valid Python
    value.

    Also patches enum parse_value for compatibility with graphql-core >= 3.2.6,
    which re-coerces input object argument defaults during query execution.
    """
    pass


def _patch_enum_parse_value(schema: GraphQLSchema) -> None:
    """Patch enum parse_value to accept already-converted Python values.

    graphql-core >= 3.2.6 coerces input object argument defaults during execution,
    which would fail on repaired enum values. This patch passes them through.
    """
    pass


class GraphQLSchemaEnumsValuesRepairVisitor(GraphQLSchemaEnumsValuesVisitor):
    def visit_schema_enum_default_value(
        self, location: "GraphQLSchemaEnumDefaultValueLocation"
    ):
        pass
