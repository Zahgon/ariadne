"""Tiny templating engine for explorers HTML.

Supports:

{{ varname }} - renders html.escaped varname from template vars
{% if var1 ... %}content{% endif %} - renders block contents if all args are true
{% ifnot var1 ... %}content{% endif %} - renders block contents if all args aren't true
{% else %} - used inside if/ifnot blocks to render alternative contents
{% json varname %} - renders json string with varname contents
"""

import html
from enum import IntEnum
from os import path

TEMPLATE_DIR = path.join(path.dirname(path.abspath(__file__)), "templates")


def read_template(template: str) -> str:
    template_path = path.join(TEMPLATE_DIR, template)
    with open(template_path, encoding="utf-8") as fp:
        return fp.read()


class Token(IntEnum):
    STR = 0
    VAR = 1
    RAW = 2
    IF = 3
    IF_NOT = 4
    ELSE = 5
    ENDIF = 6


TokenBlock = tuple[Token, str | None]


def render_template(template: str, template_vars: dict | None = None) -> str:
    pass


def parse_template(template: str):
    pass


def tokenize_template(template: str) -> list[TokenBlock]:
    pass


def tokenize_var(template: str, cursor: int) -> tuple[TokenBlock, int]:
    pass


def tokenize_block(template: str, cursor: int) -> tuple[TokenBlock, int]:
    pass


def build_template_ast(tokens: list[TokenBlock]) -> "TemplateDocument":
    pass


def ast_to_nodes(tokens: list[TokenBlock]) -> list["TemplateNode"]:
    pass


class TemplateNode:
    def render(self, template_vars) -> str:
        pass


class TemplateDocument(TemplateNode):
    def __init__(self, nodes) -> None:
        self.nodes = nodes

    def render(self, template_vars) -> str:
        pass


class TemplateText(TemplateNode):
    def __init__(self, value: str) -> None:
        self.value = value

    def render(self, template_vars) -> str:
        pass


class TemplateIfBlock(TemplateNode):
    def __init__(self, args: list[str], nodes, if_not: bool = False) -> None:
        self.args = args
        self.nodes = nodes
        self.if_not = if_not

    def render(self, template_vars) -> str:
        pass


class TemplateVariable(TemplateNode):
    def __init__(self, var_name: str, escape: bool = True) -> None:
        self.var_name = var_name
        self.escape = escape

    def render(self, template_vars) -> str:
        pass
