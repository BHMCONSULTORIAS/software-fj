"""
reserva.py
Clase Reserva: integra cliente, servicio, duración y estado.
Implementa confirmación, cancelación y procesamiento con manejo
de excepciones (try/except/else/finally y encadenamiento).
"""
from entidades import Cliente, EntidadBase
from excepciones import (ErrorSoftwareFJ, OperacionNoPermitidaError,
                         ReservaInvalidaError, ServicioNoDisponibleError)
from registro_logs import logger
from servicios import Servicio


class Reserva(EntidadBase):
    """Reserva de un servicio por parte de un cliente."""

    PENDIENTE, CONFIRMADA, CANCELADA, FALLIDA = (
        "PENDIENTE", "CONFIRMADA", "CANCELADA", "FALLIDA")

    def __init__(self, cliente=None, servicio=None, horas=None):
        # Validación de tipos: se encadena la causa original si algo falla
        if not isinstance(cliente, Cliente):
            raise ReservaInvalidaError("La reserva requiere un Cliente válido.")
        if not isinstance(servicio, Servicio):
            raise ReservaInvalidaError("La reserva requiere un Servicio válido.")
        try:
            servicio.validar_parametros(horas)
        except ErrorSoftwareFJ as causa:
            # Encadenamiento de excepciones con 'raise ... from ...'
            raise ReservaInvalidaError("Duración inválida para el servicio.") from causa
        super().__init__()
        self._cliente = cliente
        self._servicio = servicio
        self._horas = horas
        self._estado = self.PENDIENTE
        self._costo = None

    @property
    def estado(self) -> str:
        return self._estado

    @property
    def costo(self):
        return self._costo

    def confirmar(self) -> None:
        """Confirma la reserva si está pendiente y el servicio disponible."""
        if self._estado != self.PENDIENTE:
            raise OperacionNoPermitidaError(
                f"No se puede confirmar una reserva en estado {self._estado}.")
        if not self._servicio.disponible:
            raise ServicioNoDisponibleError(
                f"El servicio '{self._servicio.nombre}' no está disponible.")
        self._estado = self.CONFIRMADA

    def cancelar(self) -> None:
        """Cancela la reserva si no estaba ya cancelada."""
        if self._estado in (self.CANCELADA, self.FALLIDA):
            raise OperacionNoPermitidaError(
                f"La reserva ya está {self._estado}; no se puede cancelar.")
        self._estado = self.CANCELADA

    def procesar(self, descuento: float = 0.0) -> bool:
        """
        Procesa la reserva: confirma y calcula el costo.
        Usa try/except/else/finally. Devuelve True si fue exitosa.
        """
        try:
            self.confirmar()
            costo = self._servicio.calcular_costo(self._horas, descuento=descuento)
        except ErrorSoftwareFJ as error:
            # Cualquier error controlado marca la reserva como fallida
            self._estado = self.FALLIDA
            logger.error("Reserva #%s fallida: %s", self.id, error)
            return False
        except Exception as error:  # error inesperado: no se detiene el sistema
            self._estado = self.FALLIDA
            logger.critical("Error inesperado en reserva #%s: %r", self.id, error)
            return False
        else:
            # Solo se ejecuta si no hubo excepciones
            self._costo = costo
            logger.info("Reserva #%s procesada. Total: $%s", self.id, f"{costo:,.2f}")
            return True
        finally:
            # Siempre se ejecuta, haya o no error
            logger.debug("Fin de procesamiento de reserva #%s (estado=%s)",
                         self.id, self._estado)

    def describir(self) -> str:
        costo = f"${self._costo:,.2f}" if self._costo is not None else "N/A"
        return (f"Reserva #{self.id} | {self._cliente.nombre} -> "
                f"{self._servicio.nombre} | {self._horas} h | "
                f"{self._estado} | Total: {costo}")
