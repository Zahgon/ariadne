from collections.abc import Callable, Mapping
from types import FunctionType
from typing import (
    Any,
    Literal,
    Protocol,
    TypeVar,
    cast,
)

from graphql import is_named_type, value_from_ast_untyped
from graphql.execution.values import get_argument_values
from graphql.language import DirectiveLocation
from graphql.type import (
    GraphQLArgument,
    GraphQLDirective,
    GraphQLEnumType,
    GraphQLEnumValue,
    GraphQLField,
    GraphQLInputField,
    GraphQLInputObjectType,
    GraphQLInterfaceType,
    GraphQLList,
    GraphQLNamedType,
    GraphQLNonNull,
    GraphQLObjectType,
    GraphQLScalarType,
    GraphQLSchema,
    GraphQLUnionType,
)

VisitableSchemaType = (
    GraphQLSchema
    | GraphQLObjectType
    | GraphQLInterfaceType
    | GraphQLInputObjectType
    | GraphQLNamedType
    | GraphQLScalarType
    | GraphQLField
    | GraphQLArgument
    | GraphQLUnionType
    | GraphQLEnumType
    | GraphQLEnumValue
)

V = TypeVar("V", bound=VisitableSchemaType)
VisitableMap = dict[str, V]
IndexedObject = VisitableMap | tuple[V, ...]


Callback = Callable[..., Any]


def each(tuple_or_dict: IndexedObject, callback: Callback):
    pass


def update_each_key(object_map: VisitableMap, callback: Callback):
    """
    The callback can return None to leave the key untouched, False to remove
    the key from the array or object, or a non-null V to replace the value.
    """
    pass


class SchemaVisitor(Protocol):
    @classmethod
    def implements_visitor_method(cls, method_name: str):
        pass

    def visit_schema(self, schema: GraphQLSchema) -> None:
        pass

    def visit_scalar(self, scalar: GraphQLScalarType) -> GraphQLScalarType:
        pass

    def visit_object(self, object_: GraphQLObjectType) -> GraphQLObjectType:
        pass

    def visit_field_definition(
        self,
        field: GraphQLField,
        object_type: GraphQLObjectType | GraphQLInterfaceType,
    ) -> GraphQLField:
        pass

    def visit_argument_definition(
        self,
        argument: GraphQLArgument,
        field: GraphQLField,
        object_type: GraphQLObjectType | GraphQLInterfaceType,
    ) -> GraphQLArgument:
        pass

    def visit_interface(self, interface: GraphQLInterfaceType) -> GraphQLInterfaceType:
        pass

    def visit_union(self, union: GraphQLUnionType) -> GraphQLUnionType:
        pass

    def visit_enum(self, type_: GraphQLEnumType) -> GraphQLEnumType:
        pass

    def visit_enum_value(
        self, value: GraphQLEnumValue, enum_type: GraphQLEnumType
    ) -> GraphQLEnumValue:
        pass

    def visit_input_object(
        self, object_: GraphQLInputObjectType
    ) -> GraphQLInputObjectType:
        pass

    def visit_input_field_definition(
        self, field: GraphQLInputField, object_type: GraphQLInputObjectType
    ) -> GraphQLInputField:
        pass


def visit_schema(  # noqa: C901
    schema: GraphQLSchema,
    visitor_selector: Callable[
        [VisitableSchemaType, str], list["SchemaDirectiveVisitor"]
    ],
) -> GraphQLSchema:
    """
    Helper function that calls visitor_selector and applies the resulting
    visitors to the given type, with arguments [type, ...args].
    """
    pass


def directive_location_to_visitor_method_name(loc: DirectiveLocation):
    """
    Convert a string like "FIELD_DEFINITION" to "visit_field_definition".
    """
    pass


class SchemaDirectiveVisitor(SchemaVisitor):
    """Base class for custom GraphQL directives.

    Also implements class methods with container and management logic for
    directives at schema creation time, used by `make_executable_schema`.

    # Lifecycle

    Separate instances of the GraphQL directive are created for each GraphQL
    schema item with the directive set on it. If directive is set on two
    fields, two separate instances of a directive will be created.

    # Example schema visitors

    `SchemaDirectiveVisitor` subclasses can implement any of below methods
    that will be called when directive is applied to different elements of
    GraphQL schema:

    ```python
    from ariadne import SchemaDirectiveVisitor
    from graphql import (
        GraphQLArgument,
        GraphQLEnumType,
        GraphQLEnumValue,
        GraphQLField,
        GraphQLInputField,
        GraphQLInputObjectType,
        GraphQLInterfaceType,
        GraphQLObjectType,
        GraphQLScalarType,
        GraphQLSchema,
        GraphQLUnionType,
    )


    class MyDirective(SchemaDirectiveVisitor):
        def visit_schema(self, schema: GraphQLSchema) -> None:
            pass

        def visit_scalar(self, scalar: GraphQLScalarType) -> GraphQLScalarType:
            pass

        def visit_object(self, object_: GraphQLObjectType) -> GraphQLObjectType:
            pass

        def visit_field_definition(
            self,
            field: GraphQLField,
            object_type: Union[GraphQLObjectType, GraphQLInterfaceType],
        ) -> GraphQLField:
            pass

        def visit_argument_definition(
            self,
            argument: GraphQLArgument,
            field: GraphQLField,
            object_type: Union[GraphQLObjectType, GraphQLInterfaceType],
        ) -> GraphQLArgument:
            pass

        def visit_interface(self, interface: GraphQLInterfaceType) -> GraphQLInterfaceType:
            pass

        def visit_union(self, union: GraphQLUnionType) -> GraphQLUnionType:
            pass

        def visit_enum(self, type_: GraphQLEnumType) -> GraphQLEnumType:
            pass

        def visit_enum_value(
            self, value: GraphQLEnumValue, enum_type: GraphQLEnumType
        ) -> GraphQLEnumValue:
            pass

        def visit_input_object(self, object_: GraphQLInputObjectType) -> GraphQLInputObjectType:
            pass

        def visit_input_field_definition(
            self, field: GraphQLInputField, object_type: GraphQLInputObjectType
        ) -> GraphQLInputField:
            pass
    ```
    """  # noqa: E501

    def __init__(self, name, args, visited_type, schema, context) -> None:
        """Instantiates the directive for schema object.

        # Required arguments

        `name`: a `str` with directive's name.

        `args`: a `dict` with directive's arguments.

        `visited_type`: an GraphQL type this directive is set on.

        `schema`: the GraphQL schema instance.

        `context`: `None`, unused but present for historic reasons.
        """

        self.name = name
        self.args = args
        self.visited_type = visited_type
        self.schema = schema
        self.context = context

    @classmethod
    def get_directive_declaration(
        cls, directive_name: str, schema: GraphQLSchema
    ) -> GraphQLDirective | None:
        """Get GraphQL directive declaration from GraphQL schema by it's name.

        Returns `GraphQLDirective` object or `None`.

        # Required arguments

        `directive_name`: a `str` with name of directive in the GraphQL schema.

        `schema`: a `GraphQLSchema` instance to retrieve the directive
        declaration from.
        """
        pass

    @classmethod
    def get_declared_directives(
        cls,
        schema: GraphQLSchema,
        directive_visitors: dict[str, type["SchemaDirectiveVisitor"]],
    ) -> dict[str, GraphQLDirective]:
        """Get GraphQL directives declaration from GraphQL schema by their names.

        Returns a `dict` where keys are strings with directive names in schema
        and values are `GraphQLDirective` objects with their declarations in the
        GraphQL schema.

        # Required arguments

        `directive_name`: a `str` with name of directive in the GraphQL schema.

        `schema`: a `GraphQLSchema` instance to retrieve the directive
        declaration from.
        """
        pass

    @classmethod
    def visit_schema_directives(
        cls,
        schema: GraphQLSchema,
        directive_visitors: dict[str, type["SchemaDirectiveVisitor"]],
        *,
        context: dict[str, Any] | None = None,
    ) -> Mapping[str, list["SchemaDirectiveVisitor"]]:
        """Apply directives to the GraphQL schema.

        Applied directives mutate the GraphQL schema in place.

        Returns dict with names of GraphQL directives as keys and list of
        directive instances created for each directive name.

        # Required arguments

        `schema`: a GraphQL schema to which directives should be applied.

        `directive_visitors`: a `dict` with `str` and
        `Type[SchemaDirectiveVisitor]` pairs defining mapping of
        `SchemaDirectiveVisitor` types to their names in the GraphQL schema.

        # Optional arguments

        `context`: `None`, unused but present for historic reasons.
        """
        pass


NamedTypeMap = dict[str, GraphQLNamedType]


def heal_schema(schema: GraphQLSchema) -> GraphQLSchema:  # noqa: C901
    pass
