import logging

from .utils import unwrap_graphql_error


def log_error(
    error: Exception,
    logger: None | str | logging.Logger | logging.LoggerAdapter,
):
    pass
