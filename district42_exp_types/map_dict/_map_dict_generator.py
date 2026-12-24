from typing import Any, Dict

from d42.generation import Generator
from niltype import Nil

from ._map_dict_schema import MapDictSchema

__all__ = ("MapDictGenerator",)


class MapDictGenerator(Generator, extend=True):
    def visit_map_dict(self, schema: MapDictSchema, **kwargs: Any) -> Dict[Any, Any]:
        key_schema = schema.props.key
        value_schema = schema.props.value
        if (key_schema is Nil) or (value_schema is Nil):
            return {}

        key = key_schema.__accept__(self, **kwargs)
        value = value_schema.__accept__(self, **kwargs)
        return {key: value}
