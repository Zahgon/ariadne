from dataclasses import dataclass
from enum import Enum
from typing import Any, cast

from graphql import (
    EnumValueNode,
    GraphQLArgument,
    GraphQLEnumType,
    GraphQLField,
    GraphQLInputField,
    GraphQLInputObjectType,
    GraphQLInterfaceType,
    GraphQLList,
    GraphQLNonNull,
    GraphQLObjectType,
    GraphQLSchema,
    GraphQLType,
    InputValueDefinitionNode,
    ListValueNode,
    ObjectValueNode,
)


class GraphQLEnumsValuesVisitor:
    schema: GraphQLSchema
    enum_values: dict[str, dict[str, Any]]

    def __init__(self, schema: GraphQLSchema):
        self.enum_values = {}
        self.schema = schema

        self.visit_enum_types()
        self.visit_schema()

    def visit_enum_types(self) -> None:
        pass

    def visit_schema(self) -> None:
        pass


class GraphQLSchemaEnumsValuesVisitor(GraphQLEnumsValuesVisitor):
    def visit_schema(self) -> None:
        pass

    def visit_object(
        self,
        object_def: GraphQLObjectType | GraphQLInterfaceType,
    ) -> None:
        pass

    def visit_input(
        self,
        input_def: GraphQLInputObjectType,
    ) -> None:
        pass

    def visit_value(
        self,
        object_def: GraphQLObjectType | GraphQLInterfaceType | GraphQLInputObjectType,
        field_name: str,
        field_def: GraphQLField | GraphQLInputField,
        arg_name: str | None = None,
        arg_def: GraphQLArgument | None = None,
    ) -> None:
        pass

    def visit_list_value(
        self,
        object_def: GraphQLObjectType | GraphQLInterfaceType | GraphQLInputObjectType,
        field_name: str,
        field_def: GraphQLField | GraphQLInputField,
        arg_name: str | None,
        arg_def: GraphQLArgument | None,
        value_def: GraphQLType,
        value: Any,
    ) -> None:
        pass

    def visit_input_value(
        self,
        object_def: GraphQLObjectType | GraphQLInterfaceType | GraphQLInputObjectType,
        field_name: str,
        field_def: GraphQLField | GraphQLInputField,
        arg_name: str | None,
        arg_def: GraphQLArgument | None,
        value_def: GraphQLInputObjectType,
        value: dict,
    ) -> None:
        pass

    def visit_schema_enum_default_value(
        self, location: "GraphQLSchemaEnumDefaultValueLocation"
    ) -> None:
        pass


@dataclass(frozen=True)
class GraphQLSchemaEnumDefaultValueLocation:
    enum_name: str
    enum_value: Any
    object_name: str
    object_def: GraphQLObjectType | GraphQLInterfaceType | GraphQLInputObjectType
    field_name: str
    field_def: GraphQLField | GraphQLInputField
    arg_name: str | None = None
    arg_def: GraphQLArgument | None = None
    default_value: Any = None
    default_value_path: Any = None


class GraphQLASTEnumsValuesVisitor(GraphQLEnumsValuesVisitor):
    def visit_schema(self) -> None:
        pass

    def visit_object(
        self,
        object_def: GraphQLObjectType | GraphQLInterfaceType,
    ) -> None:
        pass

    def visit_input(
        self,
        input_def: GraphQLInputObjectType,
    ) -> None:
        pass

    def visit_value(
        self,
        object_def: GraphQLObjectType | GraphQLInterfaceType | GraphQLInputObjectType,
        field_name: str,
        field_def: GraphQLField | GraphQLInputField,
        arg_name: str | None = None,
        arg_def: GraphQLArgument | None = None,
    ) -> None:
        pass

    def visit_list_value(
        self,
        object_def: GraphQLObjectType | GraphQLInterfaceType | GraphQLInputObjectType,
        field_name: str,
        field_def: GraphQLField | GraphQLInputField,
        arg_name: str | None,
        arg_def: GraphQLArgument | None,
        value_def: GraphQLType,
        value_ast: ListValueNode,
    ) -> None:
        pass

    def visit_input_value(
        self,
        object_def: GraphQLObjectType | GraphQLInterfaceType | GraphQLInputObjectType,
        field_name: str,
        field_def: GraphQLField | GraphQLInputField,
        arg_name: str | None,
        arg_def: GraphQLArgument | None,
        value_def: GraphQLInputObjectType,
        value_ast: ObjectValueNode,
    ) -> None:
        pass

    def visit_ast_enum_default_value(
        self, location: "GraphQLASTEnumDefaultValueLocation"
    ) -> None:
        pass


@dataclass(frozen=True)
class GraphQLASTEnumDefaultValueLocation:
    enum_name: str
    enum_value: Any
    object_name: str
    object_def: GraphQLInputObjectType | GraphQLInterfaceType | GraphQLObjectType
    field_name: str
    field_def: GraphQLField | GraphQLInputField
    arg_name: str | None = None
    arg_def: GraphQLArgument | None = None
    ast_node: Any = None
    ast_node_path: Any = None


def unwrap_type(graphql_type: GraphQLType) -> GraphQLType:
    pass


def unwrap_list_type(graphql_type: GraphQLType) -> GraphQLType:
    pass


def unwrap_nonnull_type(graphql_type: GraphQLType) -> GraphQLType:
    pass


def is_graphql_list(graphql_type: GraphQLType) -> bool:
    pass


def is_raw_enum_value(value: Any) -> bool:
    # Raw enum value is a str with key name
    pass
