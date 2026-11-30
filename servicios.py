"""
servicios.py
Clase abstracta Servicio y tres servicios especializados:
ReservaSala, AlquilerEquipo y AsesoriaEspecializada.
Incluye polimorfismo, métodos sobrescritos y métodos sobrecargados.
"""
from abc import abstractmethod

from entidades import EntidadBase
from excepciones import (CalculoInconsistenteError, ParametroFaltanteError,
                         ServicioInvalidoError)


class Servicio(EntidadBase):
    """Clase abstracta que define el contrato de todo servicio de Software FJ."""

    IVA = 0.19  # Impuesto por defecto (19 %)

    def __init__(self, nombre=None, tarifa_hora=None):
        if nombre is None or str(nombre).strip() == "":
            raise ParametroFaltanteError("El servicio requiere un nombre.")
        if tarifa_hora is None:
            raise ParametroFaltanteError("El servicio requiere una tarifa por hora.")
        if not isinstance(tarifa_hora, (int, float)) or tarifa_hora <= 0:
            raise ServicioInvalidoError("La tarifa por hora debe ser un número positivo.")
        super().__init__()
        self._nombre = str(nombre).strip()
        self._tarifa_hora = float(tarifa_hora)
        self._disponible = True  # Un servicio nuevo está disponible

    # ---- propiedades de solo lectura / controladas ----
    @property
    def nombre(self) -> str:
        return self._nombre

    @property
    def tarifa_hora(self) -> float:
        return self._tarifa_hora

    @property
    def disponible(self) -> bool:
        return self._disponible

    @disponible.setter
    def disponible(self, valor: bool):
        if not isinstance(valor, bool):
            raise ServicioInvalidoError("La disponibilidad debe ser True o False.")
        self._disponible = valor

    # ---- métodos abstractos (deben sobrescribirse) ----
    @abstractmethod
    def calcular_costo_base(self, horas: float) -> float:
        """Costo sin impuestos ni descuentos; varía según el servicio."""

    @abstractmethod
    def validar_parametros(self, horas: float) -> None:
        """Valida los parámetros específicos de cada servicio."""

    # ---- método sobrecargado (variantes mediante parámetros opcionales) ----
    def calcular_costo(self, horas: float, impuesto: float = None,
                       descuento: float = 0.0) -> float:
        """
        Variantes (sobrecarga simulada con parámetros opcionales):
          calcular_costo(h)                     -> costo base + IVA por defecto
          calcular_costo(h, impuesto=0.05)      -> costo base + impuesto propio
          calcular_costo(h, impuesto, descuento)-> con impuesto y descuento
        """
        self.validar_parametros(horas)
        # Si no se indica impuesto se usa el IVA por defecto
        tasa = self.IVA if impuesto is None else impuesto
        if not 0 <= tasa <= 1 or not 0 <= descuento < 1:
            raise CalculoInconsistenteError(
                f"Impuesto ({tasa}) o descuento ({descuento}) fuera de rango.")
        base = self.calcular_costo_base(horas)
        total = base * (1 - descuento) * (1 + tasa)
        if total <= 0:
            raise CalculoInconsistenteError("El costo calculado no es positivo.")
        return round(total, 2)

    def calcular_costo_sin_impuesto(self, horas: float) -> float:
        """Otra variante: costo base sin impuestos."""
        return self.calcular_costo(horas, impuesto=0.0)

    def describir(self) -> str:
        estado = "Disponible" if self._disponible else "No disponible"
        return (f"{self.__class__.__name__} #{self.id} '{self.nombre}' - "
                f"${self.tarifa_hora:,.0f}/h - {estado}")


class ReservaSala(Servicio):
    """Servicio de reserva de salas; depende de la capacidad de la sala."""

    def __init__(self, nombre=None, tarifa_hora=None, capacidad=None):
        super().__init__(nombre, tarifa_hora)
        if capacidad is None:
            raise ParametroFaltanteError("La sala requiere una capacidad.")
        if not isinstance(capacidad, int) or capacidad <= 0:
            raise ServicioInvalidoError("La capacidad debe ser un entero positivo.")
        self._capacidad = capacidad

    def validar_parametros(self, horas: float) -> None:
        # Una sala se reserva entre 1 y 12 horas
        if not isinstance(horas, (int, float)) or not 1 <= horas <= 12:
            raise ServicioInvalidoError("Las salas se reservan de 1 a 12 horas.")

    def calcular_costo_base(self, horas: float) -> float:
        # Recargo del 10 % si la sala admite más de 20 personas
        recargo = 1.10 if self._capacidad > 20 else 1.0
        return self.tarifa_hora * horas * recargo

    def describir(self) -> str:
        return super().describir() + f" | Capacidad: {self._capacidad} personas"


class AlquilerEquipo(Servicio):
    """Servicio de alquiler de equipos; incluye depósito de garantía."""

    def __init__(self, nombre=None, tarifa_hora=None, deposito=None):
        super().__init__(nombre, tarifa_hora)
        if deposito is None or not isinstance(deposito, (int, float)) or deposito < 0:
            raise ServicioInvalidoError("El depósito debe ser un número no negativo.")
        self._deposito = float(deposito)

    def validar_parametros(self, horas: float) -> None:
        # Un equipo se alquila entre 1 y 72 horas
        if not isinstance(horas, (int, float)) or not 1 <= horas <= 72:
            raise ServicioInvalidoError("Los equipos se alquilan de 1 a 72 horas.")

    def calcular_costo_base(self, horas: float) -> float:
        # Costo por horas más el depósito de garantía
        return self.tarifa_hora * horas + self._deposito

    def describir(self) -> str:
        return super().describir() + f" | Depósito: ${self._deposito:,.0f}"


class AsesoriaEspecializada(Servicio):
    """Servicio de asesoría; la tarifa depende del nivel del asesor."""

    NIVELES = {"junior": 1.0, "senior": 1.5, "experto": 2.0}

    def __init__(self, nombre=None, tarifa_hora=None, nivel="junior"):
        super().__init__(nombre, tarifa_hora)
        if nivel not in self.NIVELES:
            raise ServicioInvalidoError(
                f"Nivel '{nivel}' no válido. Use: {', '.join(self.NIVELES)}.")
        self._nivel = nivel

    def validar_parametros(self, horas: float) -> None:
        # Una asesoría dura entre 0.5 y 8 horas
        if not isinstance(horas, (int, float)) or not 0.5 <= horas <= 8:
            raise ServicioInvalidoError("Las asesorías duran de 0.5 a 8 horas.")

    def calcular_costo_base(self, horas: float) -> float:
        return self.tarifa_hora * horas * self.NIVELES[self._nivel]

    def describir(self) -> str:
        return super().describir() + f" | Nivel: {self._nivel}"
