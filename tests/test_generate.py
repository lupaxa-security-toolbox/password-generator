"""Behaviour tests for lupaxa.password_generator.generate_password."""

from __future__ import annotations

import string

import pytest

from lupaxa.password_generator import generate_password

CONFUSABLES = set("$Ss5Bb8|Iio01lO!")
URL_UNSAFE = {"$", "&", "+", ",", "/", ":", ";", "=", "?", "@", "<", ">", "#", "%", "{", "}", "|", "^", "~", "[", "]", "\\", '"', "`"}
LOWER = set(string.ascii_lowercase)
UPPER = set(string.ascii_uppercase)
DIGITS = set(string.digits)
SYMBOLS = set(string.punctuation)


def test_default_length_is_16() -> None:
    assert len(generate_password()) == 16


def test_custom_length() -> None:
    assert len(generate_password(8)) == 8


def test_skip_lower_case() -> None:
    password = generate_password(40, skip_lower_case=True)
    assert set(password).isdisjoint(LOWER)


def test_skip_upper_case() -> None:
    password = generate_password(40, skip_upper_case=True)
    assert set(password).isdisjoint(UPPER)


def test_skip_digits() -> None:
    password = generate_password(40, skip_digits=True)
    assert set(password).isdisjoint(DIGITS)


def test_skip_symbols() -> None:
    password = generate_password(40, skip_symbols=True)
    assert set(password).isdisjoint(SYMBOLS)


def test_lower_only() -> None:
    password = generate_password(8, skip_symbols=True, skip_digits=True, skip_upper_case=True)
    assert len(password) == 8
    assert set(password) <= LOWER


def test_skip_confusables() -> None:
    password = generate_password(80, skip_confusables=True)
    assert set(password).isdisjoint(CONFUSABLES)


def test_skip_url_unsafe() -> None:
    password = generate_password(80, skip_url_unsafe=True)
    assert set(password).isdisjoint(URL_UNSAFE)


def test_default_alphabet_has_no_space_or_pound() -> None:
    password = generate_password(80)
    assert " " not in password
    assert "£" not in password


def test_minima_are_met() -> None:
    password = generate_password(16, lower=4, upper=4, digits=4, symbols=4)
    assert sum(char in LOWER for char in password) >= 4
    assert sum(char in UPPER for char in password) >= 4
    assert sum(char in DIGITS for char in password) >= 4
    assert sum(char in SYMBOLS for char in password) >= 4


def test_zero_minimum_is_valid() -> None:
    assert len(generate_password(8, digits=0)) == 8


@pytest.mark.parametrize("length", [0, -1])
def test_non_positive_length_raises(length: int) -> None:
    with pytest.raises(ValueError):
        generate_password(length)


def test_combined_minima_greater_than_length_raises() -> None:
    with pytest.raises(ValueError):
        generate_password(16, lower=8, upper=8, digits=1)


def test_minimum_on_skipped_class_raises() -> None:
    with pytest.raises(ValueError):
        generate_password(12, skip_digits=True, digits=2)


def test_empty_pool_raises() -> None:
    with pytest.raises(ValueError):
        generate_password(10, skip_lower_case=True, skip_upper_case=True, skip_digits=True, skip_symbols=True)


def test_negative_minimum_raises() -> None:
    with pytest.raises(ValueError):
        generate_password(12, digits=-1)


@pytest.mark.parametrize("value", [True, False, "16", 16.0, None])
def test_length_type_raises(value: object) -> None:
    with pytest.raises(TypeError):
        generate_password(value)  # type: ignore[arg-type]


@pytest.mark.parametrize("value", [True, "2", 2.0])
def test_minimum_type_raises(value: object) -> None:
    with pytest.raises(TypeError):
        generate_password(12, digits=value)  # type: ignore[arg-type]


def test_skip_flag_type_raises() -> None:
    with pytest.raises(TypeError):
        generate_password(12, skip_digits=1)  # type: ignore[arg-type]
