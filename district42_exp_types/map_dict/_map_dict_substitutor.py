from typing import Any, Dict

from d42.declaration import schema as schema_facade
from d42.declaration.types import DictSchema
from d42.substitution import Substitutor
from d42.substitution.errors import make_substitution_error
from niltype import Nil

from ._map_dict_schema import MapDictSchema

__all__ = ("MapDictSubstitutor",)


class MapDictSubstitutor(Substitutor, extend=True):
    def visit_map_dict(self, schema: MapDictSchema, *,
                       value: Any = Nil, **kwargs: Any) -> DictSchema:
        result = schema.__accept__(self._validator, value=value)
        if result.has_errors():
            raise make_substitution_error(result, self._formatter)

        value_schema = schema.props.value
        substituted: Dict[Any, Any] = {}
        for key, val in value.items():
            if value_schema is Nil:
                substituted[key] = self._from_native(val)
            else:
                substituted[key] = value_schema.__accept__(self, value=val, **kwargs)

        return schema_facade.dict(substituted)
