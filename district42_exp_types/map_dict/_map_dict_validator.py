from copy import deepcopy
from typing import Any

from d42.validation import ValidationResult, Validator
from niltype import Nil, Nilable
from th import PathHolder

from ._map_dict_schema import MapDictSchema

__all__ = ("MapDictValidator",)


class MapDictValidator(Validator, extend=True):
    def visit_map_dict(self, schema: MapDictSchema, *,
                       value: Any = Nil, path: Nilable[PathHolder] = Nil,
                       **kwargs: Any) -> ValidationResult:
        result = self._validation_result_factory()
        if path is Nil:
            path = self._path_holder_factory()

        if error := self._validate_type(path, value, dict):
            return result.add_error(error)

        key_schema = schema.props.key
        value_schema = schema.props.value
        if (key_schema is Nil) or (value_schema is Nil):
            return result

        for key, val in value.items():
            nested_path = deepcopy(path)[key]
            res = key_schema.__accept__(self, value=key, path=nested_path, **kwargs)
            result.add_errors(res.get_errors())
            res = value_schema.__accept__(self, value=val, path=nested_path, **kwargs)
            result.add_errors(res.get_errors())

        return result
