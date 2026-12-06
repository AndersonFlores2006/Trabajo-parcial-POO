"Sesión del usuario autenticado."

from modelos.personas import Usuario


class Sesion:
    "Mantiene el usuario autenticado durante la ejecucion (Singleton)."

    _instancia = None

    def __init__(self) -> None:
        self._usuario_actual: Usuario | None = None

    @classmethod
    def obtener(cls) -> "Sesion":
        if cls._instancia is None:
            cls._instancia = cls()
        return cls._instancia

    @property
    def usuario_actual(self) -> Usuario | None:
        return self._usuario_actual

    @property
    def esta_activa(self) -> bool:
        return self._usuario_actual is not None

    def iniciar(self, usuario: Usuario) -> None:
        self._usuario_actual = usuario

    def cerrar(self) -> None:
        self._usuario_actual = None