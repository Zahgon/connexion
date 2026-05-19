"""
This module defines URIParsers which parse query and path parameters according to OpenAPI
serialization rules.
"""

import abc
import json
import logging
import re

from connexion.exceptions import TypeValidationError
from connexion.utils import all_json, coerce_type, deep_merge

logger = logging.getLogger("connexion.decorators.uri_parsing")

QUERY_STRING_DELIMITERS = {
    "spaceDelimited": " ",
    "pipeDelimited": "|",
    "simple": ",",
    "form": ",",
}


class AbstractURIParser(metaclass=abc.ABCMeta):
    parsable_parameters = ["query", "path"]

    def __init__(self, param_defns, body_defn):
        """
        a URI parser is initialized with parameter definitions.
        When called with a request object, it handles array types in the URI
        both in the path and query according to the spec.
        Some examples include:
        - https://mysite.fake/in/path/1,2,3/            # path parameters
        - https://mysite.fake/?in_query=a,b,c           # simple query params
        - https://mysite.fake/?in_query=a|b|c           # various separators
        - https://mysite.fake/?in_query=a&in_query=b,c  # complex query params
        """
        self._param_defns = {
            p["name"]: p for p in param_defns if p["in"] in self.parsable_parameters
        }
        self._body_schema = body_defn.get("schema", {})
        self._body_encoding = body_defn.get("encoding", {})

    @property
    @abc.abstractmethod
    def param_defns(self):
        """
        returns the parameter definitions by name
        """

    @property
    @abc.abstractmethod
    def param_schemas(self):
        """
        returns the parameter schemas by name
        """

    def __repr__(self):
        """
        :rtype: str
        """
        return "<{classname}>".format(
            classname=self.__class__.__name__
        )  # pragma: no cover

    @abc.abstractmethod
    def resolve_form(self, form_data):
        """Resolve cases where form parameters are provided multiple times."""

    @abc.abstractmethod
    def resolve_query(self, query_data):
        """Resolve cases where query parameters are provided multiple times."""

    @abc.abstractmethod
    def resolve_path(self, path):
        """Resolve cases where path parameters include lists"""

    @abc.abstractmethod
    def _resolve_param_duplicates(self, values, param_defn, _in):
        """Resolve cases where query parameters are provided multiple times.
        For example, if the query string is '?a=1,2,3&a=4,5,6' the value of
        `a` could be "4,5,6", or "1,2,3" or "1,2,3,4,5,6" depending on the
        implementation.
        """

    @abc.abstractmethod
    def _split(self, value, param_defn, _in):
        """
        takes a string, a parameter definition, and a parameter type
        and returns an array that has been constructed according to
        the parameter definition.
        """

    def resolve_params(self, params, _in):
        """
        takes a dict of parameters, and resolves the values into
        the correct array type handling duplicate values, and splitting
        based on the collectionFormat defined in the spec.
        """
        pass


class OpenAPIURIParser(AbstractURIParser):
    style_defaults = {
        "path": "simple",
        "header": "simple",
        "query": "form",
        "cookie": "form",
        "form": "form",
    }





    def _make_deep_object(self, k, v):
        """consumes keys, value pairs like (a[foo][bar], "baz")
        returns (a, {"foo": {"bar": "baz"}}}, is_deep_object)
        """
        pass


    def _preprocess_deep_objects(self, query_data):
        """deep objects provide a way of rendering nested objects using query
        parameters.
        """
        pass



    @staticmethod
    def _resolve_param_duplicates(values, param_defn, _in):
        """Resolve cases where query parameters are provided multiple times.
        The default behavior is to use the first-defined value.
        For example, if the query string is '?a=1,2,3&a=4,5,6' the value of
        `a` would be "4,5,6".
        However, if 'explode' is 'True' then the duplicate values
        are concatenated together and `a` would be "1,2,3,4,5,6".
        """
        pass



class Swagger2URIParser(AbstractURIParser):
    """
    Adheres to the Swagger2 spec,
    Assumes that the last defined query parameter should be used.
    """

    parsable_parameters = ["query", "path", "formData"]






    @staticmethod
    def _resolve_param_duplicates(values, param_defn, _in):
        """Resolve cases where query parameters are provided multiple times.
        The default behavior is to use the first-defined value.
        For example, if the query string is '?a=1,2,3&a=4,5,6' the value of
        `a` would be "4,5,6".
        However, if 'collectionFormat' is 'multi' then the duplicate values
        are concatenated together and `a` would be "1,2,3,4,5,6".
        """
        pass



class FirstValueURIParser(Swagger2URIParser):
    """
    Adheres to the Swagger2 spec
    Assumes that the first defined query parameter should be used
    """

    @staticmethod
    def _resolve_param_duplicates(values, param_defn, _in):
        """Resolve cases where query parameters are provided multiple times.
        The default behavior is to use the first-defined value.
        For example, if the query string is '?a=1,2,3&a=4,5,6' the value of
        `a` would be "1,2,3".
        However, if 'collectionFormat' is 'multi' then the duplicate values
        are concatenated together and `a` would be "1,2,3,4,5,6".
        """
        pass


class AlwaysMultiURIParser(Swagger2URIParser):
    """
    Does not adhere to the Swagger2 spec, but is backwards compatible with
    connexion behavior in version 1.4.2
    """

    @staticmethod
    def _resolve_param_duplicates(values, param_defn, _in):
        """Resolve cases where query parameters are provided multiple times.
        The default behavior is to join all provided parameters together.
        For example, if the query string is '?a=1,2,3&a=4,5,6' the value of
        `a` would be "1,2,3,4,5,6".
        """
        pass
