from graphql import GraphQLError
from graphql.language import FieldNode
from graphql.validation import ValidationRule

from ..contrib.tracing.utils import is_introspection_key


class IntrospectionDisabledRule(ValidationRule):
    def enter_field(self, node: FieldNode, *_args):
        pass
