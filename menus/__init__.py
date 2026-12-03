"""Pantallas de consola del sistema."""

from .admin import MenuAdmin
from .login import MenuLogin
from .trader import MenuTrader

__all__ = ["MenuLogin", "MenuAdmin", "MenuTrader"]
