import pytest
from baby_steps import given, then, when
from d42 import schema, validate
from d42.validation.errors import TypeValidationError
from th import PathHolder

from district42_exp_types.map_dict import schema_map_dict


@pytest.mark.parametrize("value", [
    {},
    {"a": 1},
    {"a": 1, "b": 2},
])
def test_map_dict_type_validation(value):
    with given:
        sch = schema_map_dict

    with when:
        result = validate(sch, value)

    with then:
        assert result.get_errors() == []


def test_map_dict_type_validation_error():
    with given:
        sch = schema_map_dict
        value = []

    with when:
        result = validate(sch, value)

    with then:
        assert result.get_errors() == [
            TypeValidationError(PathHolder(), value, dict)
        ]


@pytest.mark.parametrize("value", [
    {},
    {"a": 1},
    {"a": 1, "b": 2},
])
def test_map_dict_keys_values_validation(value):
    with given:
        sch = schema_map_dict({schema.str: schema.int})

    with when:
        result = validate(sch, value)

    with then:
        assert result.get_errors() == []


def test_map_dict_value_validation_error():
    with given:
        sch = schema_map_dict({schema.str: schema.int})
        value = {"a": "1"}

    with when:
        result = validate(sch, value)

    with then:
        assert result.get_errors() == [
            TypeValidationError(PathHolder()["a"], "1", int)
        ]


def test_map_dict_key_validation_error():
    with given:
        sch = schema_map_dict({schema.str: schema.int})
        value = {1: 1}

    with when:
        result = validate(sch, value)

    with then:
        assert result.get_errors() == [
            TypeValidationError(PathHolder()[1], 1, str)
        ]


def test_map_dict_key_and_value_validation_errors():
    with given:
        sch = schema_map_dict({schema.str: schema.int})
        value = {1: "1"}

    with when:
        result = validate(sch, value)

    with then:
        assert result.get_errors() == [
            TypeValidationError(PathHolder()[1], 1, str),
            TypeValidationError(PathHolder()[1], "1", int),
        ]


def test_map_dict_multiple_values_validation_errors():
    with given:
        sch = schema_map_dict({schema.str: schema.int})
        value = {"a": 1, "b": "2"}

    with when:
        result = validate(sch, value)

    with then:
        assert result.get_errors() == [
            TypeValidationError(PathHolder()["b"], "2", int)
        ]


def test_map_dict_nested_validation_error():
    with given:
        sch = schema.dict({
            "users": schema_map_dict({schema.str: schema.int})
        })
        value = {"users": {"a": "1"}}

    with when:
        result = validate(sch, value)

    with then:
        assert result.get_errors() == [
            TypeValidationError(PathHolder()["users"]["a"], "1", int)
        ]


def test_map_dict_nested_map_dict_validation():
    with given:
        sch = schema_map_dict({
            schema.str: schema_map_dict({schema.str: schema.int})
        })
        value = {"a": {"b": 1}}

    with when:
        result = validate(sch, value)

    with then:
        assert result.get_errors() == []


def test_map_dict_nested_map_dict_validation_error():
    with given:
        sch = schema_map_dict({
            schema.str: schema_map_dict({schema.str: schema.int})
        })
        value = {"a": {"b": "1"}}

    with when:
        result = validate(sch, value)

    with then:
        assert result.get_errors() == [
            TypeValidationError(PathHolder()["a"]["b"], "1", int)
        ]
