"""
entidades.py
Contiene la clase abstracta EntidadBase (abstracción) y la clase
Cliente con encapsulación de datos personales y validaciones estrictas.
"""
import re
from abc import ABC, abstractmethod

from excepciones import ClienteInvalidoError, ParametroFaltanteError
from registro_logs import logger


class EntidadBase(ABC):
    """Clase abstracta que representa cualquier entidad general del sistema."""

    _contador = 0  # Contador de clase para generar identificadores únicos

    def __init__(self):
        # Se incrementa el contador y se asigna un id único e inmutable
        EntidadBase._contador += 1
        self._id = EntidadBase._contador

    @property
    def id(self) -> int:
        """Identificador de solo lectura (encapsulación)."""
        return self._id

    @abstractmethod
    def describir(self) -> str:
        """Cada entidad debe describirse a sí misma (polimorfismo)."""


class Cliente(EntidadBase):
    """Cliente de Software FJ con datos personales encapsulados."""

    # Expresiones regulares para validar correo y teléfono
    _PATRON_EMAIL = re.compile(r"^[\w.+-]+@[\w-]+\.[\w.-]+$")
    _PATRON_TEL = re.compile(r"^\d{7,10}$")

    def __init__(self, nombre=None, documento=None, email=None, telefono=None):
        # Se validan primero los parámetros obligatorios
        faltantes = [k for k, v in {"nombre": nombre, "documento": documento,
                                    "email": email, "telefono": telefono}.items()
                     if v is None or str(v).strip() == ""]
        if faltantes:
            raise ParametroFaltanteError(
                f"Faltan datos del cliente: {', '.join(faltantes)}")
        super().__init__()
        # Los atributos son privados; se asignan mediante los setters validados
        self.nombre = nombre
        self.documento = documento
        self.email = email
        self.telefono = telefono

    # ---- nombre ----
    @property
    def nombre(self) -> str:
        return self.__nombre

    @nombre.setter
    def nombre(self, valor: str):
        if not isinstance(valor, str) or len(valor.strip()) < 3:
            raise ClienteInvalidoError("El nombre debe tener al menos 3 caracteres.")
        if any(c.isdigit() for c in valor):
            raise ClienteInvalidoError("El nombre no puede contener números.")
        self.__nombre = valor.strip().title()

    # ---- documento ----
    @property
    def documento(self) -> str:
        return self.__documento

    @documento.setter
    def documento(self, valor):
        valor = str(valor).strip()
        if not valor.isdigit() or not 6 <= len(valor) <= 12:
            raise ClienteInvalidoError(
                "El documento debe ser numérico de 6 a 12 dígitos.")
        self.__documento = valor

    # ---- email ----
    @property
    def email(self) -> str:
        return self.__email

    @email.setter
    def email(self, valor: str):
        if not self._PATRON_EMAIL.match(str(valor).strip()):
            raise ClienteInvalidoError(f"Correo electrónico inválido: '{valor}'.")
        self.__email = str(valor).strip().lower()

    # ---- teléfono ----
    @property
    def telefono(self) -> str:
        return self.__telefono

    @telefono.setter
    def telefono(self, valor):
        if not self._PATRON_TEL.match(str(valor).strip()):
            raise ClienteInvalidoError("El teléfono debe tener de 7 a 10 dígitos.")
        self.__telefono = str(valor).strip()

    def describir(self) -> str:
        """Implementación del método abstracto de EntidadBase."""
        return (f"Cliente #{self.id}: {self.nombre} | Doc: {self.documento} | "
                f"{self.email} | Tel: {self.telefono}")

    def __str__(self) -> str:
        return self.describir()
