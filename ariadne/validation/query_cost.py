from functools import reduce
from operator import add, mul
from typing import Any, cast

from graphql import (
    GraphQLError,
    GraphQLInterfaceType,
    GraphQLObjectType,
    GraphQLSchema,
    get_named_type,
)
from graphql.execution.values import get_argument_values
from graphql.language import (
    BooleanValueNode,
    FieldNode,
    FragmentDefinitionNode,
    FragmentSpreadNode,
    InlineFragmentNode,
    IntValueNode,
    ListValueNode,
    Node,
    OperationDefinitionNode,
    OperationType,
    StringValueNode,
)
from graphql.type import GraphQLFieldMap
from graphql.validation import ValidationContext
from graphql.validation.rules import ASTValidationRule, ValidationRule

cost_directive = """
directive @cost(complexity: Int, multipliers: [String!], 
useMultipliers: Boolean) on FIELD | FIELD_DEFINITION
"""


CostAwareNode = (
    FieldNode
    | FragmentDefinitionNode
    | FragmentSpreadNode
    | InlineFragmentNode
    | OperationDefinitionNode
)


class CostValidator(ValidationRule):
    context: ValidationContext
    maximum_cost: int
    default_cost: int = 0
    default_complexity: int = 1
    variables: dict | None = None
    cost_map: dict[str, dict[str, Any]] | None = None

    def __init__(
        self,
        context: ValidationContext,
        maximum_cost: int,
        *,
        default_cost: int = 0,
        default_complexity: int = 1,
        variables: dict | None = None,
        cost_map: dict[str, dict[str, Any]] | None = None,
    ) -> None:
        super().__init__(context)

        self.maximum_cost = maximum_cost
        self.variables = variables
        self.cost_map = cost_map
        self.default_cost = default_cost
        self.default_complexity = default_complexity
        self.cost = 0
        self.operation_multipliers: list[Any] = []

    def compute_node_cost(  # noqa C901
        self, node: CostAwareNode, type_def, parent_multipliers=None
    ):
        pass

    def enter_operation_definition(self, node, key, parent, path, ancestors):
        pass

    def leave_operation_definition(self, node, key, parent, path, ancestors):
        pass

    def compute_cost(self, multipliers=None, use_multipliers=True, complexity=None):
        pass

    def get_args_from_cost_map(
        self, node: FieldNode, parent_type: str, field_args: dict
    ):
        pass

    def get_args_from_directives(self, directives, field_args):
        pass

    def get_multipliers_from_list_node(self, multipliers: list[Node], field_args):
        pass

    def get_multipliers_from_string(
        self, multipliers: list[str], field_args: dict
    ) -> list[int]:
        pass

    def get_cost_exceeded_error(self) -> GraphQLError:
        pass


def validate_cost_map(cost_map: dict[str, dict[str, Any]], schema: GraphQLSchema):
    pass


def report_error(context: ValidationContext, error: Exception):
    pass


def cost_analysis_message(maximum_cost: int, cost: int) -> str:
    pass


def cost_validator(
    maximum_cost: int,
    *,
    default_cost: int = 0,
    default_complexity: int = 1,
    variables: dict | None = None,
    cost_map: dict[str, dict[str, Any]] | None = None,
) -> type[ASTValidationRule]:
    pass
