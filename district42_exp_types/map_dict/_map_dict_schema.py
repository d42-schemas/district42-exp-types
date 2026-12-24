from typing import Any, Dict, cast

from d42.declaration import DeclarationError, GenericSchema, Props, Schema, SchemaVisitor
from d42.declaration import SchemaVisitorReturnType as ReturnType
from d42.declaration.errors import make_already_declared_error, make_invalid_type_error
from niltype import Nil, Nilable

__all__ = ("MapDictProps", "MapDictSchema",)


def _hash_schema(self: Schema[Any]) -> int:
    return hash(repr(self))


if Schema.__hash__ is None:
    setattr(Schema, "__hash__", _hash_schema)


class MapDictProps(Props):
    @property
    def key(self) -> Nilable[GenericSchema]:
        return self.get("key")

    @property
    def value(self) -> Nilable[GenericSchema]:
        return self.get("value")


class MapDictSchema(Schema[MapDictProps]):
    def __accept__(self, visitor: SchemaVisitor[ReturnType], **kwargs: Any) -> ReturnType:
        return cast(ReturnType, visitor.visit_map_dict(self, **kwargs))

    def __call__(self, /, mapping: Dict[GenericSchema, GenericSchema]) -> "MapDictSchema":
        if not isinstance(mapping, dict):
            raise make_invalid_type_error(self, mapping, (dict,))

        if self.props.key is not Nil:
            raise make_already_declared_error(self)

        if len(mapping) != 1:
            raise DeclarationError(f"`{self!r}` expects a dict with exactly one key/value pair")

        (key, val), = mapping.items()

        if not isinstance(key, Schema):
            raise make_invalid_type_error(self, key, (Schema,))

        if not isinstance(val, Schema):
            raise make_invalid_type_error(self, val, (Schema,))

        return self.__class__(self.props.update(key=key, value=val))
