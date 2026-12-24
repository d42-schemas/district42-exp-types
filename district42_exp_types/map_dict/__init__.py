from d42.custom_type import register_type

from ._map_dict_generator import MapDictGenerator
from ._map_dict_representor import MapDictRepresentor
from ._map_dict_schema import MapDictProps, MapDictSchema
from ._map_dict_substitutor import MapDictSubstitutor
from ._map_dict_validator import MapDictValidator

schema_map_dict = register_type("map_dict", MapDictSchema)

__all__ = ("MapDictSchema", "MapDictProps", "schema_map_dict",
           "MapDictGenerator", "MapDictRepresentor", "MapDictSubstitutor", "MapDictValidator",)
