from baby_steps import given, then, when
from d42 import schema
from d42.declaration import DeclarationError
from pytest import raises

from district42_exp_types.map_dict import MapDictSchema, schema_map_dict


def test_map_dict_declaration():
    with when:
        sch = schema_map_dict

    with then:
        assert isinstance(sch, MapDictSchema)


def test_map_dict_key_value_declaration():
    with given:
        key = schema.str
        val = schema.int

    with when:
        sch = schema_map_dict({key: val})

    with then:
        assert sch.props.key == key
        assert sch.props.value == val


def test_map_dict_schema_keys_declaration():
    with given:
        key = schema.str
        val = schema.int

    with when:
        sch = schema_map_dict({key: val})

    with then:
        assert sch == schema_map_dict({schema.str: schema.int})


def test_map_dict_nested_declaration():
    with when:
        sch = schema.dict({
            "users": schema_map_dict({schema.str: schema.dict({"id": schema.int})})
        })

    with then:
        assert sch == schema.dict({
            "users": schema_map_dict({
                schema.str: schema.dict({"id": schema.int})
            })
        })


def test_map_dict_invalid_mapping_type_declaration_error():
    with when, raises(Exception) as exception:
        schema_map_dict(set())

    with then:
        assert exception.type is DeclarationError
        assert str(exception.value) == ("`schema.map_dict` value must be an instance of 'dict', "
                                        "instance of 'set' set() given")


def test_map_dict_empty_mapping_declaration_error():
    with when, raises(Exception) as exception:
        schema_map_dict({})

    with then:
        assert exception.type is DeclarationError
        assert str(exception.value) == (
            "`schema.map_dict` expects a dict with exactly one key/value pair"
        )


def test_map_dict_multiple_pairs_declaration_error():
    with when, raises(Exception) as exception:
        schema_map_dict({
            schema.str: schema.int,
            schema.int: schema.str,
        })

    with then:
        assert exception.type is DeclarationError
        assert str(exception.value) == (
            "`schema.map_dict` expects a dict with exactly one key/value pair"
        )


def test_map_dict_invalid_key_type_declaration_error():
    with when, raises(Exception) as exception:
        schema_map_dict({"key": schema.int})

    with then:
        assert exception.type is DeclarationError
        assert str(exception.value) == ("`schema.map_dict` value must be an instance of "
                                        "'Schema', instance of 'str' 'key' given")


def test_map_dict_invalid_value_type_declaration_error():
    with when, raises(Exception) as exception:
        schema_map_dict({schema.str: "value"})

    with then:
        assert exception.type is DeclarationError
        assert str(exception.value) == ("`schema.map_dict` value must be an instance of "
                                        "'Schema', instance of 'str' 'value' given")


def test_map_dict_already_declared_declaration_error():
    with given:
        sch = schema_map_dict({schema.str: schema.int})

    with when, raises(Exception) as exception:
        sch({schema.str: schema.int})

    with then:
        assert exception.type is DeclarationError
        assert str(exception.value) == f"`{sch!r}` is already declared"
