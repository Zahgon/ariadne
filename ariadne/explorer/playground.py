import json
from typing import Any

from .explorer import Explorer
from .template import read_template, render_template

PLAYGROUND_HTML = read_template("playground.html")

SettingsDict = dict[str, str | int | bool | dict[str, str]]


class ExplorerPlayground(Explorer):
    def __init__(
        self,
        title: str = "Ariadne GraphQL",
        share_enabled: bool = False,
        editor_cursor_shape: str | None = None,
        editor_font_family: str | None = None,
        editor_font_size: int | None = None,
        editor_reuse_headers: bool | None = None,
        editor_theme: str | None = None,
        general_beta_updates: bool | None = None,
        prettier_print_width: int | None = None,
        prettier_tab_width: int | None = None,
        prettier_use_tabs: bool | None = None,
        request_credentials: str | None = None,
        request_global_headers: dict[str, str] | None = None,
        schema_polling_enable: bool | None = None,
        schema_polling_endpoint_filter: str | None = None,
        schema_polling_interval: int | None = None,
        schema_disable_comments: bool | None = None,
        tracing_hide_tracing_response: bool | None = None,
        tracing_tracing_supported: bool | None = None,
        query_plan_hide_query_plan_response: bool | None = None,
    ) -> None:
        settings = self.build_settings(
            editor_cursor_shape=editor_cursor_shape,
            editor_font_family=editor_font_family,
            editor_font_size=editor_font_size,
            editor_reuse_headers=editor_reuse_headers,
            editor_theme=editor_theme,
            general_beta_updates=general_beta_updates,
            prettier_print_width=prettier_print_width,
            prettier_tab_width=prettier_tab_width,
            prettier_use_tabs=prettier_use_tabs,
            request_credentials=request_credentials,
            request_global_headers=request_global_headers,
            schema_polling_enable=schema_polling_enable,
            schema_polling_endpoint_filter=schema_polling_endpoint_filter,
            schema_polling_interval=schema_polling_interval,
            schema_disable_comments=schema_disable_comments,
            tracing_hide_tracing_response=tracing_hide_tracing_response,
            tracing_tracing_supported=tracing_tracing_supported,
            query_plan_hide_query_plan_response=query_plan_hide_query_plan_response,
        )

        self.parsed_html = render_template(
            PLAYGROUND_HTML,
            {
                "title": title,
                "settings": json.dumps(settings) if settings else None,
                "share_enabled": str(share_enabled).lower(),
            },
        )

    def build_settings(  # noqa: C901
        self,
        editor_cursor_shape: str | None = None,
        editor_font_family: str | None = None,
        editor_font_size: int | None = None,
        editor_reuse_headers: bool | None = None,
        editor_theme: str | None = None,
        general_beta_updates: bool | None = None,
        prettier_print_width: int | None = None,
        prettier_tab_width: int | None = None,
        prettier_use_tabs: bool | None = None,
        request_credentials: str | None = None,
        request_global_headers: dict[str, str] | None = None,
        schema_polling_enable: bool | None = None,
        schema_polling_endpoint_filter: str | None = None,
        schema_polling_interval: int | None = None,
        schema_disable_comments: bool | None = None,
        tracing_hide_tracing_response: bool | None = None,
        tracing_tracing_supported: bool | None = None,
        query_plan_hide_query_plan_response: bool | None = None,
    ) -> SettingsDict:
        pass

    def html(self, request: Any) -> str:
        pass
