"""CLI tests for password-generator."""

from __future__ import annotations

import sys

import pytest

from lupaxa.password_generator.cli import main
from lupaxa.password_generator.version import get_version


def test_default_prints_one_password(capsys: pytest.CaptureFixture[str]) -> None:
    assert main([]) == 0
    lines = capsys.readouterr().out.splitlines()
    assert len(lines) == 1
    assert len(lines[0]) == 16


def test_passwords_one(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["--passwords", "1"]) == 0
    assert len(capsys.readouterr().out.splitlines()) == 1


def test_passwords_ten(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["--passwords", "10", "--length", "8"]) == 0
    lines = capsys.readouterr().out.splitlines()
    assert len(lines) == 10
    assert all(len(line) == 8 for line in lines)


@pytest.mark.parametrize("count", ["0", "11"])
def test_passwords_out_of_range(count: str, capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["--passwords", count]) == 2
    assert capsys.readouterr().err


def test_skip_digits(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["--length", "40", "--skip-digits"]) == 0
    password = capsys.readouterr().out.strip()
    assert password.isascii()
    assert not any(char.isdigit() for char in password)


def test_minima(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["--length", "16", "--lower", "4", "--upper", "4", "--digits", "4", "--symbols", "4"]) == 0
    password = capsys.readouterr().out.strip()
    assert sum(char.islower() for char in password) >= 4
    assert sum(char.isupper() for char in password) >= 4
    assert sum(char.isdigit() for char in password) >= 4
    assert sum(not char.isalnum() for char in password) >= 4


def test_generation_error_exits_2(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["--length", "16", "--lower", "8", "--upper", "8", "--digits", "1"]) == 2
    assert capsys.readouterr().err


def test_score_prints_password_then_card(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["--score"]) == 0
    output = capsys.readouterr().out
    lines = output.splitlines()
    assert len(lines[0]) == 16
    assert "/ 100" in output or "Not scored" in output or "Very" in output or "Strong" in output or "Fair" in output or "Weak" in output


def test_default_run_does_not_import_checker(capsys: pytest.CaptureFixture[str]) -> None:
    for name in [module for module in sys.modules if module == "lupaxa.password_strength" or module.startswith("lupaxa.password_strength.")]:
        del sys.modules[name]
    assert main([]) == 0
    capsys.readouterr()
    assert "lupaxa.password_strength" not in sys.modules


def test_help_exits_0() -> None:
    with pytest.raises(SystemExit) as exc:
        main(["--help"])
    assert exc.value.code == 0


def test_version(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as exc:
        main(["--version"])
    assert exc.value.code == 0
    assert get_version() in capsys.readouterr().out
