"""Generate a random password."""

from lupaxa.password_generator.generate import generate_password
from lupaxa.password_generator.version import __version__, get_version

__all__ = ["__version__", "generate_password", "get_version"]
