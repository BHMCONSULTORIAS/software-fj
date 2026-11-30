"""
main.py
Sistema Integral de Gestión de Clientes, Servicios y Reservas - Software FJ.
Punto de entrada: ejecuta una simulación de 12 operaciones (válidas e
inválidas) sin base de datos. Solo se usa un archivo para los logs.
"""
from entidades import Cliente
from excepciones import ErrorSoftwareFJ
from registro_logs import logger
from reserva import Reserva
from servicios import AlquilerEquipo, AsesoriaEspecializada, ReservaSala


class SistemaFJ:
    """Gestor central: guarda clientes, servicios y reservas en listas."""

    def __init__(self):
        self.clientes, self.servicios, self.reservas = [], [], []

    def registrar(self, lista, fabrica, descripcion):
        """
        Crea un objeto con la 'fabrica' (lambda) y lo agrega a 'lista'.
        Maneja errores sin detener el programa. Devuelve el objeto o None.
        """
        try:
            objeto = fabrica()
        except ErrorSoftwareFJ as error:
            print(f"   [ERROR CONTROLADO] {descripcion}: {error}")
            logger.error("%s: %s", descripcion, error)
            if error.__cause__ is not None:  # excepción encadenada (raise ... from ...)
                print(f"      Causa original: {error.__cause__}")
                logger.error("   Causa original: %s", error.__cause__)
            return None
        except Exception as error:
            print(f"   [ERROR INESPERADO] {descripcion}: {error!r}")
            logger.critical("%s: %r", descripcion, error)
            return None
        else:
            lista.append(objeto)
            print(f"   [OK] {objeto.describir()}")
            logger.info("%s: %s", descripcion, objeto.describir())
            return objeto
        finally:
            logger.debug("Operación finalizada: %s", descripcion)


def paso(n, texto):
    """Imprime el encabezado de cada operación simulada."""
    print(f"\n=== Operación {n}: {texto} ===")


def main():
    fj = SistemaFJ()
    logger.info("===== INICIO DE SIMULACIÓN SOFTWARE FJ =====")

    paso(1, "Registro VÁLIDO de cliente")
    ana = fj.registrar(fj.clientes, lambda: Cliente(
        "ana pérez", "1065432100", "ana.perez@mail.com", "3001234567"), "Cliente Ana")

    paso(2, "Registro INVÁLIDO de cliente (correo mal formado)")
    fj.registrar(fj.clientes, lambda: Cliente(
        "Luis Gómez", "1065999000", "luis-sin-arroba", "3109876543"), "Cliente Luis")

    paso(3, "Registro INVÁLIDO de cliente (datos faltantes)")
    fj.registrar(fj.clientes, lambda: Cliente(nombre="Marta Ruiz"), "Cliente Marta")

    paso(4, "Registro VÁLIDO de otro cliente")
    carlos = fj.registrar(fj.clientes, lambda: Cliente(
        "Carlos Mejía", "77123456", "carlos@mail.com", "3205550000"), "Cliente Carlos")

    paso(5, "Creación CORRECTA de servicio: sala de 30 personas")
    sala = fj.registrar(fj.servicios, lambda: ReservaSala(
        "Sala Ejecutiva", 80000, 30), "Servicio sala")

    paso(6, "Creación CORRECTA de servicio: alquiler de portátil")
    equipo = fj.registrar(fj.servicios, lambda: AlquilerEquipo(
        "Portátil Gamer", 15000, 50000), "Servicio equipo")

    paso(7, "Creación CORRECTA de servicio: asesoría senior")
    asesoria = fj.registrar(fj.servicios, lambda: AsesoriaEspecializada(
        "Asesoría en Redes", 60000, "senior"), "Servicio asesoría")

    paso(8, "Creación INCORRECTA de servicio (tarifa negativa)")
    fj.registrar(fj.servicios, lambda: AlquilerEquipo(
        "Proyector", -5000, 10000), "Servicio proyector")

    paso(9, "Reserva EXITOSA (Ana -> sala, 3 h, con 10 % de descuento)")
    r1 = fj.registrar(fj.reservas, lambda: Reserva(ana, sala, 3), "Reserva 1")
    if r1:
        r1.procesar(descuento=0.10)
        print(f"   {r1.describir()}")

    paso(10, "Reserva FALLIDA (duración fuera de rango: encadenamiento)")
    fj.registrar(fj.reservas, lambda: Reserva(carlos, sala, 40), "Reserva 2")

    paso(11, "Reserva FALLIDA (servicio no disponible)")
    equipo.disponible = False
    r3 = fj.registrar(fj.reservas, lambda: Reserva(carlos, equipo, 5), "Reserva 3")
    if r3:
        r3.procesar()
        print(f"   {r3.describir()}")

    paso(12, "Cancelación válida y cancelación repetida (operación no permitida)")
    r4 = fj.registrar(fj.reservas, lambda: Reserva(ana, asesoria, 2), "Reserva 4")
    if r4:
        for intento in (1, 2):
            try:
                r4.cancelar()
            except ErrorSoftwareFJ as error:
                print(f"   [ERROR CONTROLADO] Intento {intento}: {error}")
                logger.error("Cancelación reserva #%s: %s", r4.id, error)
            else:
                print(f"   [OK] Intento {intento}: reserva cancelada.")
                logger.info("Reserva #%s cancelada", r4.id)

    paso(13, "Cálculo con variantes sobrecargadas (asesoría 2 h)")
    print(f"   Con IVA por defecto : ${asesoria.calcular_costo(2):,.2f}")
    print(f"   Sin impuesto        : ${asesoria.calcular_costo_sin_impuesto(2):,.2f}")
    print(f"   Imp. 5 % y desc. 20%: ${asesoria.calcular_costo(2, 0.05, 0.20):,.2f}")
    try:
        asesoria.calcular_costo(2, 0.19, 1.5)  # descuento absurdo
    except ErrorSoftwareFJ as error:
        print(f"   [ERROR CONTROLADO] {error}")
        logger.error("Cálculo inconsistente: %s", error)

    paso(14, "Resumen final")
    print(f"   Clientes registrados : {len(fj.clientes)}")
    print(f"   Servicios creados    : {len(fj.servicios)}")
    print(f"   Reservas en el sistema: {len(fj.reservas)}")
    for r in fj.reservas:
        print("   -", r.describir())

    logger.info("===== FIN DE SIMULACIÓN: el sistema siguió estable =====")
    print("\nSimulación finalizada sin interrupciones. Revise logs/software_fj.log")


if __name__ == "__main__":
    main()
