"""Pantallas del perfil trader.

Responsable: Enzo.
"""

from datetime import datetime, timedelta

from gestores import (
    GestorContrapartes,
    GestorMercado,
    GestorOperaciones,
    GestorPlantillas,
    Sesion,
)
from gestores.mercado import PAR_MONEDA
from modelos.operaciones import NDF, Forward, Operacion
from modelos.personas import Contraparte
from modelos.plantillas import Plantilla
from patrones import CalculoForward, CalculoNDF, FabricaOperaciones
from servicios.calculos import (
    calcular_dias_entre,
    calcular_liquidacion_ndf,
    calcular_resultado_forward,
)
from servicios.validaciones import (
    DatoInvalidoError,
    ErrorSimulador,
    validar_entero_positivo,
    validar_fecha,
    validar_monto,
    validar_rango_fechas,
    validar_tasa,
    validar_texto,
    validar_tipo_cambio,
    validar_tipo_operacion,
)

from .comunes import (
    LINEA,
    SUBRAYADO,
    confirmar,
    encabezado,
    leer_dato,
    leer_opcion,
    mostrar_error,
    mostrar_exito,
    pausa,
)

FORMATO_FECHA = "%d/%m/%Y"


def _sumar_dias(fecha: str, dias: int) -> str:
    return (datetime.strptime(fecha, FORMATO_FECHA) + timedelta(days=dias)).strftime(FORMATO_FECHA)


def _validador_fecha_posterior(fecha_inicio: str, descripcion: str):
    """Crea un validador que exige una fecha posterior a fecha_inicio."""

    def validar(valor: str) -> str:
        fecha = validar_fecha(valor)
        validar_rango_fechas(fecha_inicio, fecha, descripcion)
        return fecha

    return validar


class MenuTrader:
    """Menú y pantallas del trader."""

    def __init__(
        self,
        gestor_operaciones: GestorOperaciones,
        gestor_plantillas: GestorPlantillas,
        gestor_contrapartes: GestorContrapartes,
        gestor_mercado: GestorMercado | None = None,
        fabrica: FabricaOperaciones | None = None,
    ) -> None:
        self._gestor_operaciones = gestor_operaciones
        self._gestor_plantillas = gestor_plantillas
        self._gestor_contrapartes = gestor_contrapartes
        self._gestor_mercado = gestor_mercado or GestorMercado()
        self._fabrica = fabrica or FabricaOperaciones()
        # Strategy: cada tipo de operación tiene su forma de calcular.
        self._estrategias = {"Forward": CalculoForward(), "NDF": CalculoNDF()}

    # ------------------------------------------------------------------
    # Menú principal
    # ------------------------------------------------------------------
    def mostrar(self) -> bool:
        """Bucle del menú del trader.

        Devuelve True si el usuario eligió salir del programa y False si
        solo cerró sesión.

        =============================================================
            Mesa de Trading – Dólares USD/PEN
        =============================================================

          [1] Registrar operación Forward
          [2] Registrar operación NDF
          [3] Listar operaciones registradas
          [4] Buscar operación por ID
          [5] Comparar operaciones
          [6] Crear plantilla de simulación
          [7] Aplicar plantilla a nueva operación
          [8] Ver datos de mercado
          [9] Actualizar datos de mercado
          [10] Cerrar sesión
          [0] Salir

        =============================================================
        Seleccione una opción: _
        """
        acciones = {
            "1": self.pantalla_registrar_forward,
            "2": self.pantalla_registrar_ndf,
            "3": self.pantalla_listar_operaciones,
            "4": self.pantalla_buscar_operacion,
            "5": self.pantalla_comparar_operaciones,
            "6": self.pantalla_crear_plantilla,
            "7": self.pantalla_aplicar_plantilla,
            "8": self.pantalla_ver_mercado,
            "9": self.pantalla_actualizar_mercado,
        }
        while True:
            encabezado("Mesa de Trading – Dólares USD/PEN")
            print()
            print("  [1] Registrar operación Forward")
            print("  [2] Registrar operación NDF")
            print("  [3] Listar operaciones registradas")
            print("  [4] Buscar operación por ID")
            print("  [5] Comparar operaciones")
            print("  [6] Crear plantilla de simulación")
            print("  [7] Aplicar plantilla a nueva operación")
            print("  [8] Ver datos de mercado")
            print("  [9] Actualizar datos de mercado")
            print("  [10] Cerrar sesión")
            print("  [0] Salir")
            print()
            print(LINEA)
            opcion = leer_opcion(["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "10"])
            if opcion == "10":
                mostrar_exito("Sesión cerrada.")
                return False
            if opcion == "0":
                return True
            try:
                acciones[opcion]()
            except (ErrorSimulador, ValueError, TypeError) as error:
                # Red de seguridad: ningún error inesperado cierra el programa.
                mostrar_error(error)
                pausa()

    # ------------------------------------------------------------------
    # Registro de operaciones
    # ------------------------------------------------------------------
    def pantalla_registrar_forward(self) -> None:
        """Registro de operación Forward (HU-01, HU-03, HU-04, HU-05, HU-13)."""
        encabezado("REGISTRAR OPERACIÓN FORWARD")
        self._registrar("forward", self._preguntar_plantilla("forward"))

    def pantalla_registrar_ndf(self) -> None:
        """Registro de operación NDF (HU-02, HU-03, HU-04, HU-13)."""
        encabezado("REGISTRAR OPERACIÓN NDF")
        self._registrar("ndf", self._preguntar_plantilla("ndf"))

    def _preguntar_plantilla(self, tipo: str) -> Plantilla | None:
        """Ofrece usar una plantilla del mismo tipo antes de ingresar los datos."""
        disponibles = [
            p for p in self._gestor_plantillas.listar()
            if validar_tipo_operacion(p.tipo_operacion) == tipo
        ]
        if not disponibles or not confirmar("¿Desea usar una plantilla?"):
            return None
        return self._seleccionar_plantilla(disponibles)

    def _registrar(self, tipo: str, plantilla: Plantilla | None = None) -> None:
        """Flujo común de registro de Forward y NDF, con o sin plantilla."""
        if not self._gestor_contrapartes.listar():
            mostrar_error(
                DatoInvalidoError(
                    "No hay contrapartes registradas. Solicite al administrador que registre una."
                )
            )
            pausa()
            return

        trader = Sesion.obtener().usuario_actual
        mercado = self._gestor_mercado.mercado
        print("\nIngrese los datos de la operación (Enter acepta el valor entre corchetes):\n")

        contraparte = self._pedir_contraparte(plantilla.contraparte if plantilla else None)
        monto = leer_dato("Monto (USD)              ", validar_monto)
        tc_pactado = leer_dato(
            "TC pactado               ",
            validar_tipo_cambio,
            plantilla.tc_pactado if plantilla else None,
        )
        hoy = datetime.now().strftime(FORMATO_FECHA)
        fecha_operacion = leer_dato("Fecha de operación       ", validar_fecha, hoy)
        venc_defecto = (
            _sumar_dias(fecha_operacion, plantilla.dias_vencimiento) if plantilla else None
        )
        fecha_vencimiento = leer_dato(
            "Fecha de vencimiento     ",
            _validador_fecha_posterior(fecha_operacion, "fecha de vencimiento"),
            venc_defecto,
        )
        dias = calcular_dias_entre(fecha_operacion, fecha_vencimiento)
        datos = dict(
            contraparte=contraparte,
            par_moneda=plantilla.par_moneda if plantilla else PAR_MONEDA,
            monto=monto,
            tc_pactado=tc_pactado,
            fecha_operacion=fecha_operacion,
            fecha_vencimiento=fecha_vencimiento,
            trader=trader,
        )

        print(SUBRAYADO)
        if tipo == "forward":
            spot = leer_dato("TC spot de referencia    ", validar_tipo_cambio, f"{mercado.spot:.4f}")
            mercado_op = self._gestor_mercado.mercado_con_spot(spot)
            puntos = mercado_op.calcular_puntos_forward(dias)
            tc_forward = mercado_op.calcular_tc_forward(dias)
            resultado = calcular_resultado_forward(monto, tc_forward, tc_pactado)
            print(SUBRAYADO)
            print(f"  Plazo                    : {dias} días")
            print(f"  Puntos forward           : {puntos:.4f}")
            print(f"  TC forward (spot+puntos) : {tc_forward:.4f}")
            print(f"  Resultado estimado (PEN) : {resultado:,.2f}")
            datos.update(mercado=mercado_op, dias=dias, con_entrega=True)
        else:
            fecha_fixing = leer_dato(
                "Fecha de fixing          ",
                self._validador_fixing(fecha_operacion, fecha_vencimiento),
                fecha_vencimiento,
            )
            tc_fixing = leer_dato("TC fixing (proveedor)    ", validar_tipo_cambio)
            tc_forward = mercado.calcular_tc_forward(dias)
            liquidacion = calcular_liquidacion_ndf(monto, tc_fixing, tc_pactado)
            print(SUBRAYADO)
            print(f"  Plazo                    : {dias} días")
            print(f"  TC forward referencial   : {tc_forward:.4f}")
            print(f"  Liquidación NDF (PEN)    : {liquidacion:,.2f}")
            datos.update(fecha_fixing=fecha_fixing, tc_fixing=tc_fixing)

        print(LINEA)
        if not confirmar("¿Desea guardar la operación?"):
            print("  Registro cancelado.")
            return
        try:
            operacion = self._fabrica.crear_operacion(tipo, **datos)
            self._gestor_operaciones.registrar(operacion)
            mostrar_exito(f"Operación {operacion.id_operacion} registrada.")
        except (ErrorSimulador, ValueError) as error:
            mostrar_error(error)
        pausa()

    @staticmethod
    def _validador_fixing(fecha_operacion: str, fecha_vencimiento: str):
        def validar(valor: str) -> str:
            fecha = validar_fecha(valor)
            validar_rango_fechas(fecha_operacion, fecha, "fecha de fixing")
            if calcular_dias_entre(fecha, fecha_vencimiento) < 0:
                raise DatoInvalidoError(
                    f"La fecha de fixing no puede ser posterior al vencimiento ({fecha_vencimiento})."
                )
            return fecha

        return validar

    def _pedir_contraparte(self, defecto: Contraparte | None = None) -> Contraparte:
        """Muestra las contrapartes disponibles y pide el RUC hasta encontrarla."""
        print("  Contrapartes disponibles:")
        for c in self._gestor_contrapartes.listar():
            print(f"    - {c.ruc}  {c.nombre}")
        return leer_dato(
            "RUC de la contraparte    ",
            self._gestor_contrapartes.buscar_por_ruc,
            defecto.ruc if defecto else None,
        )

    # ------------------------------------------------------------------
    # Consultas
    # ------------------------------------------------------------------
    def pantalla_listar_operaciones(self) -> None:
        """Listado de operaciones (HU-09)."""
        encabezado("OPERACIONES REGISTRADAS")
        operaciones = self._gestor_operaciones.listar()
        if not operaciones:
            print("\n  No hay operaciones registradas en esta sesión.")
            pausa()
            return
        print(
            f"\n  {'ID':<9}{'Tipo':<9}{'Cliente':<18}{'Monto USD':>14}  "
            f"{'TC pact.':<9}{'F. operac.':<12}{'F. venc.':<12}{'Trader'}"
        )
        print("  " + "-" * 100)
        for op in operaciones:
            print(
                f"  {op.id_operacion:<9}{op.tipo:<9}{op.contraparte.nombre[:17]:<18}"
                f"{op.monto:>14,.2f}  {op.tc_pactado:<9.4f}{op.fecha_operacion:<12}"
                f"{op.fecha_vencimiento:<12}{op.trader.nombre if op.trader else '-'}"
            )
        print(f"\n  Total: {len(operaciones)} operación(es).")
        pausa()

    def pantalla_buscar_operacion(self) -> None:
        """Búsqueda por ID (HU-10)."""
        encabezado("BUSCAR OPERACIÓN POR ID")
        id_operacion = leer_dato("Ingrese el ID de la operación", lambda v: validar_texto(v, "ID"))
        print(SUBRAYADO)
        try:
            self._mostrar_detalle(self._gestor_operaciones.buscar(id_operacion))
        except ErrorSimulador as error:
            mostrar_error(error)
        pausa()

    def _mostrar_detalle(self, op: Operacion) -> None:
        print(f"  ID                 : {op.id_operacion}")
        print(f"  Tipo               : {op.tipo}")
        print(f"  Par                : {op.par_moneda}")
        print(f"  Contraparte        : {op.contraparte.nombre} (RUC {op.contraparte.ruc})")
        print(f"  Monto (USD)        : {op.monto:,.2f}")
        print(f"  TC pactado         : {op.tc_pactado:.4f}")
        print(f"  Fecha de operación : {op.fecha_operacion}")
        print(f"  Fecha vencimiento  : {op.fecha_vencimiento}")
        if isinstance(op, Forward):
            print(f"  Spot de referencia : {op.mercado.spot:.4f}")
            print(f"  Plazo              : {op.dias} días")
            print(f"  Puntos forward     : {op.calcular_puntos_forward():.4f}")
            print(f"  TC forward         : {op.calcular_tc_forward():.4f}")
            print(f"  Modalidad          : {'Con entrega física' if op.con_entrega else 'Sin entrega'}")
        elif isinstance(op, NDF):
            print(f"  Fecha de fixing    : {op.fecha_fixing}")
            print(f"  TC fixing          : {op.tc_fixing:.4f}")
            print("  Modalidad          : Liquidación por diferencias")
        resultado = self._estrategias[op.tipo].calcular(op)
        print(f"  Resultado (PEN)    : {resultado:,.2f}")
        print(f"  Trader             : {op.trader.nombre if op.trader else '-'}")

    def pantalla_comparar_operaciones(self) -> None:
        """Comparación de dos operaciones (HU-11)."""
        encabezado("COMPARAR OPERACIONES")
        if len(self._gestor_operaciones.listar()) < 2:
            print("\n  Se necesitan al menos dos operaciones registradas para comparar.")
            pausa()
            return
        ids = ", ".join(op.id_operacion for op in self._gestor_operaciones.listar())
        print(f"\n  Operaciones disponibles: {ids}\n")
        uno = leer_dato("ID de la primera operación", self._gestor_operaciones.buscar)
        dos = leer_dato("ID de la segunda operación", self._gestor_operaciones.buscar)
        print(SUBRAYADO)
        try:
            print(self._gestor_operaciones.comparar(uno.id_operacion, dos.id_operacion))
        except ErrorSimulador as error:
            mostrar_error(error)
        pausa()

    # ------------------------------------------------------------------
    # Plantillas
    # ------------------------------------------------------------------
    def pantalla_crear_plantilla(self) -> None:
        """Creación de plantilla (HU-12)."""
        encabezado("CREAR PLANTILLA DE SIMULACIÓN")
        print("\nIngrese los parámetros reutilizables:\n")
        nombre = leer_dato("Nombre de la plantilla   ", lambda v: validar_texto(v, "nombre"))
        contraparte = None
        if self._gestor_contrapartes.listar() and confirmar("¿Asociar una contraparte?"):
            contraparte = self._pedir_contraparte()
        par = leer_dato("Par de monedas           ", lambda v: validar_texto(v, "par").upper(), PAR_MONEDA)
        tc_pactado = leer_dato("TC pactado               ", validar_tipo_cambio)
        dias = leer_dato(
            "Días al vencimiento      ",
            lambda v: validar_entero_positivo(v, "días al vencimiento"),
            90,
        )
        tipo = leer_dato("Tipo (1=Forward, 2=NDF)  ", validar_tipo_operacion)
        print(LINEA)
        if not confirmar("¿Desea guardar la plantilla?"):
            print("  Creación cancelada.")
            return
        plantilla = Plantilla(
            nombre.upper(), contraparte, par, tc_pactado, dias,
            "Forward" if tipo == "forward" else "NDF",
        )
        try:
            self._gestor_plantillas.crear(plantilla)
            mostrar_exito(f"Plantilla {plantilla.codigo} - {plantilla.nombre} guardada.")
        except ErrorSimulador as error:
            mostrar_error(error)
        pausa()

    def _seleccionar_plantilla(self, plantillas: list[Plantilla]) -> Plantilla:
        print("\n  Plantillas disponibles:")
        for p in plantillas:
            print(f"    {p.mostrar_datos()}")
        return leer_dato("Código o nombre de la plantilla", self._gestor_plantillas.buscar)

    def pantalla_aplicar_plantilla(self) -> None:
        """Aplicación de plantilla (HU-13)."""
        encabezado("APLICAR PLANTILLA A NUEVA OPERACIÓN")
        plantillas = self._gestor_plantillas.listar()
        if not plantillas:
            print("\n  No hay plantillas creadas. Use la opción [6] para crear una.")
            pausa()
            return
        plantilla = self._seleccionar_plantilla(plantillas)
        print(SUBRAYADO)
        print(f"  Par de monedas  : {plantilla.par_moneda}")
        print(f"  TC pactado      : {plantilla.tc_pactado:.4f}")
        print(f"  Tipo            : {plantilla.tipo_operacion}")
        print(f"  Plazo           : {plantilla.dias_vencimiento} días")
        print(SUBRAYADO)
        self._registrar(validar_tipo_operacion(plantilla.tipo_operacion), plantilla)

    # ------------------------------------------------------------------
    # Datos de mercado
    # ------------------------------------------------------------------
    def pantalla_ver_mercado(self) -> None:
        """Consulta de datos de mercado (HU-03, 5.3.10)."""
        encabezado("DATOS DE MERCADO VIGENTES")
        print()
        print(self._gestor_mercado.mostrar_datos())
        pausa()

    def pantalla_actualizar_mercado(self) -> None:
        """Actualización de spot y tasas (HU-03, 5.3.9)."""
        encabezado("ACTUALIZAR DATOS DE MERCADO")
        mercado = self._gestor_mercado.mercado
        print("\nEnter mantiene el valor actual. Tasas en decimal (0.055 = 5.5%).\n")
        spot = leer_dato("Spot             ", validar_tipo_cambio, f"{mercado.spot:.4f}")
        tasa_local = leer_dato("Tasa local (PEN) ", validar_tasa, f"{mercado.tasa_local:.4f}")
        tasa_ext = leer_dato("Tasa extranjera  ", validar_tasa, f"{mercado.tasa_extranjera:.4f}")
        print(LINEA)
        if not confirmar("¿Desea actualizar los datos de mercado?"):
            print("  Actualización cancelada.")
            return
        self._gestor_mercado.actualizar(spot, tasa_local, tasa_ext)
        mostrar_exito("Datos de mercado actualizados.")
        pausa()
