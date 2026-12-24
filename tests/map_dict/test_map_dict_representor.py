from baby_steps import given, then, when
from d42 import schema
from d42.representation import represent

from district42_exp_types.map_dict import schema_map_dict


def test_map_dict_representation():
    with given:
        sch = schema_map_dict

    with when:
        res = represent(sch)

    with then:
        assert res == "schema.map_dict"


def test_map_dict_schemas_representation():
    with given:
        sch = schema_map_dict({schema.str: schema.int})

    with when:
        res = represent(sch)

    with then:
        assert res == "\n".join([
            "schema.map_dict({",
            "    schema.str: schema.int",
            "})",
        ])


def test_map_dict_nested_representation():
    with given:
        sch = schema.dict({
            "users": schema_map_dict({schema.str: schema.int})
        })

    with when:
        res = represent(sch)

    with then:
        assert res == "\n".join([
            "schema.dict({",
            "    'users': schema.map_dict({",
            "        schema.str: schema.int",
            "    })",
            "})",
        ])
