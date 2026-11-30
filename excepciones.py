"""
excepciones.py
Jerarquía de excepciones personalizadas del sistema Software FJ.
Todas heredan de ErrorSoftwareFJ para poder capturarlas de forma
general o específica según la necesidad.
"""


class ErrorSoftwareFJ(Exception):
    """Excepción base de todo el sistema Software FJ."""

    def __init__(self, mensaje: str, codigo: str = "FJ-000"):
        # Se guarda el código de error para facilitar el registro en logs
        self.codigo = codigo
        # Se invoca al constructor de Exception con el mensaje descriptivo
        super().__init__(mensaje)

    def __str__(self) -> str:
        # Formato uniforme: [CODIGO] mensaje
        return f"[{self.codigo}] {super().__str__()}"


class ClienteInvalidoError(ErrorSoftwareFJ):
    """Se lanza cuando los datos de un cliente no son válidos."""

    def __init__(self, mensaje: str):
        super().__init__(mensaje, "FJ-CLI")


class ParametroFaltanteError(ErrorSoftwareFJ):
    """Se lanza cuando falta un parámetro obligatorio."""

    def __init__(self, mensaje: str):
        super().__init__(mensaje, "FJ-PAR")


class ServicioInvalidoError(ErrorSoftwareFJ):
    """Se lanza cuando los parámetros de un servicio son incorrectos."""

    def __init__(self, mensaje: str):
        super().__init__(mensaje, "FJ-SRV")


class ServicioNoDisponibleError(ErrorSoftwareFJ):
    """Se lanza cuando se intenta usar un servicio no disponible."""

    def __init__(self, mensaje: str):
        super().__init__(mensaje, "FJ-DIS")


class ReservaInvalidaError(ErrorSoftwareFJ):
    """Se lanza cuando una reserva no puede crearse o procesarse."""

    def __init__(self, mensaje: str):
        super().__init__(mensaje, "FJ-RES")


class OperacionNoPermitidaError(ErrorSoftwareFJ):
    """Se lanza cuando una operación no es válida para el estado actual."""

    def __init__(self, mensaje: str):
        super().__init__(mensaje, "FJ-OPE")


class CalculoInconsistenteError(ErrorSoftwareFJ):
    """Se lanza cuando un cálculo de costos produce un valor inválido."""

    def __init__(self, mensaje: str):
        super().__init__(mensaje, "FJ-CAL")
