from baby_steps import given, then, when
from d42 import schema, validate
from d42.generation import generate

from district42_exp_types.map_dict import schema_map_dict


def test_map_dict_generation():
    with given:
        sch = schema_map_dict

    with when:
        res = generate(sch)

    with then:
        assert res == {}


def test_map_dict_key_value_generation():
    with given:
        key = "key"
        val = 42
        sch = schema_map_dict({schema.str(key): schema.int(val)})

    with when:
        res = generate(sch)

    with then:
        assert res == {key: val}


def test_map_dict_schemas_generation():
    with given:
        sch = schema_map_dict({schema.str: schema.int})

    with when:
        res = generate(sch)

    with then:
        assert isinstance(res, dict)
        assert len(res) == 1
        assert validate(sch, res).get_errors() == []


def test_map_dict_nested_generation():
    with given:
        sch = schema_map_dict({
            schema.str("user"): schema.dict({"id": schema.int(42)})
        })

    with when:
        res = generate(sch)

    with then:
        assert res == {"user": {"id": 42}}
