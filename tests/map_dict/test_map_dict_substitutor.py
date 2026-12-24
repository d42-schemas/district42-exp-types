from baby_steps import given, then, when
from d42 import schema, substitute
from d42.substitution.errors import SubstitutionError
from pytest import raises

from district42_exp_types.map_dict import schema_map_dict


def test_map_dict_substitution():
    with given:
        sch = schema_map_dict({schema.str: schema.int})

    with when:
        res = substitute(sch, {"a": 1, "b": 2})

    with then:
        assert res == schema.dict({"a": schema.int(1), "b": schema.int(2)})
        assert res != sch


def test_map_dict_empty_substitution():
    with given:
        sch = schema_map_dict({schema.str: schema.int})

    with when:
        res = substitute(sch, {})

    with then:
        assert res == schema.dict({})


def test_map_dict_bare_substitution():
    with given:
        sch = schema_map_dict

    with when:
        res = substitute(sch, {"a": 1, "b": "2"})

    with then:
        assert res == schema.dict({"a": schema.int(1), "b": schema.str("2")})


def test_map_dict_nested_substitution():
    with given:
        sch = schema_map_dict({
            schema.str: schema.dict({"id": schema.int})
        })

    with when:
        res = substitute(sch, {"a": {"id": 1}})

    with then:
        assert res == schema.dict({"a": schema.dict({"id": schema.int(1)})})


def test_map_dict_invalid_value_substitution_error():
    with given:
        sch = schema_map_dict({schema.str: schema.int})

    with when, raises(Exception) as exception:
        substitute(sch, {"a": "1"})

    with then:
        assert exception.type is SubstitutionError


def test_map_dict_invalid_key_substitution_error():
    with given:
        sch = schema_map_dict({schema.str: schema.int})

    with when, raises(Exception) as exception:
        substitute(sch, {1: 1})

    with then:
        assert exception.type is SubstitutionError


def test_map_dict_invalid_value_type_substitution_error():
    with given:
        sch = schema_map_dict({schema.str: schema.int})

    with when, raises(Exception) as exception:
        substitute(sch, ["a"])

    with then:
        assert exception.type is SubstitutionError
