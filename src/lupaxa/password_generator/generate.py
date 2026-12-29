"""Generate one random password."""

from __future__ import annotations

import secrets
import string

CONFUSABLE_CHARS = frozenset("$Ss5Bb8|Iio01lO!")
URL_UNSAFE = frozenset({"$", "&", "+", ",", "/", ":", ";", "=", "?", "@", "<", ">", "#", "%", "{", "}", "|", "^", "~", "[", "]", "\\", '"', "`"})


def generate_password(
    length: int = 16,
    *,
    skip_lower_case: bool = False,
    skip_upper_case: bool = False,
    skip_digits: bool = False,
    skip_symbols: bool = False,
    skip_confusables: bool = False,
    skip_url_unsafe: bool = False,
    lower: int | None = None,
    upper: int | None = None,
    digits: int | None = None,
    symbols: int | None = None,
) -> str:
    """Return one password of ``length`` characters."""
    _require_int("length", length)
    _require_bool("skip_lower_case", skip_lower_case)
    _require_bool("skip_upper_case", skip_upper_case)
    _require_bool("skip_digits", skip_digits)
    _require_bool("skip_symbols", skip_symbols)
    _require_bool("skip_confusables", skip_confusables)
    _require_bool("skip_url_unsafe", skip_url_unsafe)
    minima = {
        "lower": _optional_minimum("lower", lower),
        "upper": _optional_minimum("upper", upper),
        "digits": _optional_minimum("digits", digits),
        "symbols": _optional_minimum("symbols", symbols),
    }
    if length < 1:
        raise ValueError("length must be a positive number")
    pools = {
        "lower": _pool(string.ascii_lowercase, skip_lower_case, skip_confusables, False),
        "upper": _pool(string.ascii_uppercase, skip_upper_case, skip_confusables, False),
        "digits": _pool(string.digits, skip_digits, skip_confusables, False),
        "symbols": _pool(string.punctuation, skip_symbols, skip_confusables, skip_url_unsafe),
    }
    full = "".join(pools.values())
    if not full:
        raise ValueError("character pool is empty")
    total = 0
    for name, minimum in minima.items():
        if minimum is None:
            continue
        if minimum < 0:
            raise ValueError(f"{name} minimum must not be negative")
        if not pools[name]:
            raise ValueError(f"{name} minimum needs that character class")
        total += minimum
    if total > length:
        raise ValueError("combined minima must be less than or equal to length")
    chars: list[str] = []
    for name, minimum in minima.items():
        if minimum:
            chars.extend(secrets.choice(pools[name]) for _ in range(minimum))
    chars.extend(secrets.choice(full) for _ in range(length - len(chars)))
    if any(minimum for minimum in minima.values() if minimum):
        secrets.SystemRandom().shuffle(chars)
    return "".join(chars)


def _require_int(name: str, value: object) -> None:
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(f"{name} must be an int")


def _require_bool(name: str, value: object) -> None:
    if not isinstance(value, bool):
        raise TypeError(f"{name} must be a bool")


def _optional_minimum(name: str, value: int | None) -> int | None:
    if value is None:
        return None
    _require_int(name, value)
    return value


def _pool(source: str, skip: bool, skip_confusables: bool, skip_url_unsafe: bool) -> str:
    if skip:
        return ""
    chars = source
    if skip_confusables:
        chars = "".join(char for char in chars if char not in CONFUSABLE_CHARS)
    if skip_url_unsafe:
        chars = "".join(char for char in chars if char not in URL_UNSAFE)
    return chars
