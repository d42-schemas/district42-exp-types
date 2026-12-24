from typing import Any

from d42.representation import Representor
from niltype import Nil

from ._map_dict_schema import MapDictSchema

__all__ = ("MapDictRepresentor",)


class MapDictRepresentor(Representor, extend=True):
    def visit_map_dict(self, schema: MapDictSchema, *, indent: int = 0, **kwargs: Any) -> str:
        r = f"{self._name}.map_dict"

        key_schema = schema.props.key
        value_schema = schema.props.value
        if (key_schema is Nil) or (value_schema is Nil):
            return r

        key_repr = key_schema.__accept__(self, indent=indent + self._indent, **kwargs)
        value_repr = value_schema.__accept__(self, indent=indent + self._indent, **kwargs)
        r += "({{\n{indent}{key}: {value}\n{close}}})".format(
            indent=" " * (indent + self._indent),
            key=key_repr,
            value=value_repr,
            close=" " * indent,
        )
        return r
