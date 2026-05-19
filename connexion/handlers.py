"""
This module defines error handlers, operations that produce proper response problems.
"""

import logging

from .exceptions import ResolverProblem

logger = logging.getLogger("connexion.handlers")

RESOLVER_ERROR_ENDPOINT_RANDOM_DIGITS = 6


class ResolverErrorHandler:
    """
    Handler for responding to ResolverError.
    """

    def __init__(self, status_code, exception):
        self.status_code = status_code
        self.exception = exception


    def handle(self, *args, **kwargs):
        raise ResolverProblem(
            detail=self.exception.args[0],
            status=self.status_code,
        )



    def get_path_parameter_types(self):
        return {}




    async def __call__(self, *args, **kwargs):
        raise ResolverProblem(
            detail=self.exception.args[0],
            status=self.status_code,
        )
