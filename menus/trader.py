"Pantallas del perfil trader."

from datetime import datetime, timedelta

from gestores import (
    GestorContrapartes,
    GestorMercado,
    GestorOperaciones,
    GestorPlantillas,
)

from menus.comunes import (
    LINEA,
    SUBRAYADO,
    confirmar,
    encabezado,
    leer_fecha,
    leer_monto,
    leer_opcion,
    leer_tasa,
    leer_texto,
    leer_tipo_cambio,
    limpiar_pantalla,
    mostrar_error,
    pausa,
)

from modelos.operaciones import Forward, NDF, Operacion
from modelos.personas import Contraparte, Trader
from modelos.plantillas import Plantilla
from patrones.fabrica import FabricaOperaciones
from servicios.validaciones import ErrorSimulador, NoEncontradoError

class MenuTrader:

    def __init__(
        self,
        gestor_operaciones: GestorOperaciones,
        gestor_plantillas: GestorPlantillas,
        gestor_contrapartes: GestorContrapartes,
        gestor_mercado: GestorMercado,
        trader: Trader,
        fabrica: FabricaOperaciones | None = None,
    ) -> None:
        self._gestor_operaciones = gestor_operaciones
        self._gestor_plantillas = gestor_plantillas
        self._gestor_contrapartes = gestor_contrapartes
        self._gestor_mercado = gestor_mercado
        self._trader = trader
        self._fabrica = fabrica if fabrica is not None else FabricaOperaciones()

    def mostrar(self) -> str:
        while True:
            limpiar_pantalla()
            self._pantalla_menu()
            opcion = leer_opcion(
                "Seleccione una opcion: ",
                ["1", "2", "3", "4", "5", "6", "7", "8", "9", "0"],
            )
            try:
                if opcion == "1":
                    self.pantalla_registrar_forward()
                elif opcion == "2":
                    self.pantalla_registrar_ndf()
                elif opcion == "3":
                    self.pantalla_listar_operaciones()
                elif opcion == "4":
                    self.pantalla_buscar_operacion()
                elif opcion == "5":
                    self.pantalla_comparar_operaciones()
                elif opcion == "6":
                    self.pantalla_crear_plantilla()
                elif opcion == "7":
                    self.pantalla_aplicar_plantilla()
                elif opcion == "8":
                    self.pantalla_actualizar_mercado()
                elif opcion == "9":
                    self.pantalla_ver_mercado()
                elif opcion == "0":
                    return "salir"
            except (ErrorSimulador, ValueError) as error:
                mostrar_error(error)
                pausa()

    def _pantalla_menu(self) -> None:
        print(LINEA)
        print("    SIMULADOR DE OPERACIONES FORWARD Y NDF - BCP")
        print("    Mesa de Trading - Dolares USD/PEN")
        print(LINEA)
        print("\n  [1] Registrar operacion Forward")
        print("  [2] Registrar operacion NDF")
        print("  [3] Listar operaciones registradas")
        print("  [4] Buscar operacion por ID")
        print("  [5] Comparar operaciones")
        print("  [6] Crear plantilla de simulacion")
        print("  [7] Aplicar plantilla a nueva operacion")
        print("  [8] Actualizar datos de mercado")
        print("  [9] Ver datos de mercado")
        print("  [0] Salir")
        print(f"\n{LINEA}")

    def pantalla_registrar_forward(self) -> None:
        limpiar_pantalla()
        encabezado("REGISTRAR OPERACION FORWARD")
        print("\nIngrese los datos de la operacion:\n")

        contraparte = self._pedir_contraparte()
        par_moneda = leer_texto("  Par de monedas           [USD/PEN]: ", "par de monedas", "USD/PEN")
        monto = leer_monto("  Monto (USD)              : ")
        tc_pactado = leer_tipo_cambio("  Tipo de cambio pactado   : ")
        fecha_operacion = leer_fecha(
            "  Fecha de operacion       [dd/mm/aaaa]: ",
            datetime.now().strftime("%d/%m/%Y"),
        )
        fecha_vencimiento = leer_fecha("  Fecha de vencimiento     : ")
        con_entrega = confirmar("  Con entrega fisica?")

        spot = leer_tipo_cambio(
            f"  Spot de referencia       [{self._gestor_mercado.mercado.spot:.4f}]: ",
            self._gestor_mercado.mercado.spot,
        )
        dias = self._dias_entre(fecha_operacion, fecha_vencimiento)
        mercado = self._gestor_mercado.crear_mercado_con_spot(spot)

        operacion = self._crear_operacion(
            "forward",
            contraparte=contraparte,
            par_moneda=par_moneda,
            monto=monto,
            tc_pactado=tc_pactado,
            fecha_operacion=fecha_operacion,
            fecha_vencimiento=fecha_vencimiento,
            trader=self._trader,
            mercado=mercado,
            dias=dias,
            con_entrega=con_entrega,
        )
        self._mostrar_resultado_forward(operacion)
        self._confirmar_y_registrar(operacion)

    def pantalla_registrar_ndf(self) -> None:
        limpiar_pantalla()
        encabezado("REGISTRAR OPERACION NDF\n(Non-Deliverable Forward)")
        print("\nIngrese los datos de la operacion:\n")

        contraparte = self._pedir_contraparte()
        par_moneda = leer_texto("  Par de monedas           [USD/PEN]: ", "par de monedas", "USD/PEN")
        monto = leer_monto("  Monto (USD)              : ")
        tc_pactado = leer_tipo_cambio("  Tipo de cambio pactado   : ")
        fecha_operacion = leer_fecha(
            "  Fecha de operacion       [dd/mm/aaaa]: ",
            datetime.now().strftime("%d/%m/%Y"),
        )
        fecha_vencimiento = leer_fecha("  Fecha de vencimiento     : ")
        fecha_fixing = leer_fecha("  Fecha de fixing          : ")
        tc_fixing = leer_tipo_cambio("  Tipo de cambio fixing    : ")

        self._dias_entre(fecha_operacion, fecha_vencimiento)

        operacion = self._crear_operacion(
            "ndf",
            contraparte=contraparte,
            par_moneda=par_moneda,
            monto=monto,
            tc_pactado=tc_pactado,
            fecha_operacion=fecha_operacion,
            fecha_vencimiento=fecha_vencimiento,
            trader=self._trader,
            fecha_fixing=fecha_fixing,
            tc_fixing=tc_fixing,
        )
        self._mostrar_resultado_ndf(operacion)
        self._confirmar_y_registrar(operacion)

    def pantalla_listar_operaciones(self) -> None:
        limpiar_pantalla()
        encabezado("LISTA DE OPERACIONES REGISTRADAS")
        operaciones = self._gestor_operaciones.listar()

        if not operaciones:
            print("\n  No hay operaciones registradas en esta sesion.")
            pausa()
            return

        print(
            f"\n  {'N':<3} {'ID':<9} {'TIPO':<9} {'CLIENTE':<24} "
            f"{'MONTO USD':>11} {'TC PACTADO':>10} {'VENCIMIENTO':<12}"
        )
        print("  --- --------- --------- ------------------------ ----------- ----------- ------------")
        for numero, operacion in enumerate(operaciones, start=1):
            cliente = operacion.contraparte.nombre[:24]
            print(
                f"  {numero:<3} {operacion.id_operacion:<9} {operacion.tipo:<9} "
                f"{cliente:<24} {operacion.monto:>11,.2f} {operacion.tc_pactado:>10.4f} "
                f"{operacion.fecha_vencimiento:<12}"
            )
        print(f"\n{LINEA}")
        print(f"Total de operaciones registradas: {len(operaciones)}")
        pausa()

    def pantalla_buscar_operacion(self) -> None:
        limpiar_pantalla()
        encabezado("BUSCAR OPERACION")
        id_operacion = leer_texto(
            "\nIngrese el ID de la operacion: ",
            "ID de operacion",
        )
        operacion = self._gestor_operaciones.buscar(id_operacion)

        print(f"\n{SUBRAYADO}")
        print(f"  ID                  : {operacion.id_operacion}")
        print(f"  Tipo                : {operacion.tipo}")
        print(f"  Cliente             : {operacion.contraparte.nombre}")
        print(f"  Par de monedas      : {operacion.par_moneda}")
        print(f"  Monto               : {operacion.monto:,.2f} USD")
        print(f"  Tipo cambio pactado : {operacion.tc_pactado:.4f}")
        print(f"  Fecha de operacion  : {operacion.fecha_operacion}")
        print(f"  Fecha vencimiento   : {operacion.fecha_vencimiento}")
        self._imprimir_detalle_especifico(operacion)
        print(SUBRAYADO)
        pausa("Presione Enter para volver al menu...")

    def pantalla_comparar_operaciones(self) -> None:
        limpiar_pantalla()
        encabezado("COMPARAR OPERACIONES")
        id_uno = leer_texto("\nIngrese el ID de la primera operacion  : ", "ID de operacion")
        id_dos = leer_texto("Ingrese el ID de la segunda operacion  : ", "ID de operacion")

        print(f"\n{SUBRAYADO}")
        print(self._gestor_operaciones.comparar(id_uno, id_dos))
        print(SUBRAYADO)
        pausa("Presione Enter para volver al menu...")

    def pantalla_crear_plantilla(self) -> None:
        limpiar_pantalla()
        encabezado("CREAR PLANTILLA DE SIMULACION")
        print("\nIngrese los datos base de la plantilla:\n")
        nombre = leer_texto("  Nombre de la plantilla   : ", "nombre de la plantilla")
        par_moneda = leer_texto("  Par de monedas           [USD/PEN]: ", "par de monedas", "USD/PEN")
        tc_pactado = leer_tipo_cambio("  Tipo de cambio pactado   : ")
        dias = self._leer_dias()
        tipo_operacion = self._leer_tipo_operacion()

        plantilla = Plantilla(
            nombre,
            None,
            par_moneda,
            tc_pactado,
            dias,
            tipo_operacion,
        )
        self._gestor_plantillas.crear(plantilla)

        print(f"\n{SUBRAYADO}")
        print("  Plantilla guardada exitosamente.")
        print(f"  Codigo de plantilla: {plantilla.codigo}")
        print(SUBRAYADO)
        pausa("Presione Enter para volver al menu...")

    def pantalla_aplicar_plantilla(self) -> None:
        limpiar_pantalla()
        encabezado("APLICAR PLANTILLA")
        plantillas = self._gestor_plantillas.listar()
        if not plantillas:
            print("\n  No hay plantillas registradas.")
            pausa()
            return

        print("\nPlantillas disponibles:\n")
        for numero, plantilla in enumerate(plantillas, start=1):
            print(f"  [{numero}] {plantilla.codigo} - {plantilla.nombre}")

        opcion = leer_opcion(
            "\nSeleccione una plantilla: ",
            [str(numero) for numero in range(1, len(plantillas) + 1)],
        )
        # Se trabaja sobre una copia: los ajustes no modifican la plantilla guardada.
        plantilla = plantillas[int(opcion) - 1].clonar()

        print(f"\n{SUBRAYADO}")
        print("  Datos cargados desde la plantilla:")
        print(f"  - Par de monedas         : {plantilla.par_moneda}")
        print(f"  - Tipo de cambio pactado : {plantilla.tc_pactado:.4f}")
        print(f"  - Tipo de operacion      : {plantilla.tipo_operacion}")

        print("\nAjuste los valores si lo necesita (Enter para mantenerlos):\n")
        plantilla.tc_pactado = leer_tipo_cambio(
            f"  Tipo de cambio pactado   [{plantilla.tc_pactado:.4f}]: ",
            plantilla.tc_pactado,
        )

        print("\nIngrese los datos faltantes:\n")
        contraparte = self._pedir_contraparte()
        monto = leer_monto("  Monto (USD)              : ")
        hoy = datetime.now()
        fecha_operacion = hoy.strftime("%d/%m/%Y")
        vencimiento_sugerido = (hoy + timedelta(days=plantilla.dias_vencimiento)).strftime("%d/%m/%Y")
        fecha_vencimiento = leer_fecha(
            f"  Fecha de vencimiento     [{vencimiento_sugerido}]: ",
            vencimiento_sugerido,
        )
        dias = self._dias_entre(fecha_operacion, fecha_vencimiento)

        datos = dict(
            contraparte=contraparte,
            par_moneda=plantilla.par_moneda,
            monto=monto,
            tc_pactado=plantilla.tc_pactado,
            fecha_operacion=fecha_operacion,
            fecha_vencimiento=fecha_vencimiento,
            trader=self._trader,
        )

        if plantilla.tipo_operacion.lower() == "forward":
            spot = leer_tipo_cambio(
                f"  Spot de referencia       [{self._gestor_mercado.mercado.spot:.4f}]: ",
                self._gestor_mercado.mercado.spot,
            )
            mercado = self._gestor_mercado.crear_mercado_con_spot(spot)
            operacion = self._crear_operacion("forward", mercado=mercado, dias=dias, **datos)
            self._mostrar_resultado_forward(operacion)
        else:
            fecha_fixing = leer_fecha("  Fecha de fixing          : ")
            tc_fixing = leer_tipo_cambio("  Tipo de cambio fixing    : ")
            operacion = self._crear_operacion(
                "ndf", fecha_fixing=fecha_fixing, tc_fixing=tc_fixing, **datos
            )
            self._mostrar_resultado_ndf(operacion)

        self._confirmar_y_registrar(operacion)

    def pantalla_actualizar_mercado(self) -> None:
        limpiar_pantalla()
        encabezado("ACTUALIZAR DATOS DE MERCADO")
        print("\nIngrese los nuevos datos:\n")
        mercado = self._gestor_mercado.mercado
        spot = leer_tipo_cambio(f"  Spot                     [{mercado.spot:.4f}]: ", mercado.spot)
        tasa_local = leer_tasa(
            f"  Tasa local (%)           [{mercado.tasa_local * 100:.2f}]: ",
            mercado.tasa_local,
        )
        tasa_extranjera = leer_tasa(
            f"  Tasa extranjera (%)      [{mercado.tasa_extranjera * 100:.2f}]: ",
            mercado.tasa_extranjera,
        )
        self._gestor_mercado.actualizar(spot, tasa_local, tasa_extranjera)
        print("\n  Datos de mercado actualizados correctamente.")
        pausa()

    def pantalla_ver_mercado(self) -> None:
        limpiar_pantalla()
        encabezado("DATOS DE MERCADO ACTUALES")
        print()
        print(self._gestor_mercado.mostrar_datos(90))
        print(SUBRAYADO)
        pausa("Presione Enter para volver al menu...")

    def _pedir_contraparte(self) -> Contraparte:
        """Pide el nombre del cliente y devuelve la contraparte YA registrada.

        El trader no crea contrapartes: solo el administrador las registra (HU-08).
        Si el nombre no existe, se avisa, se muestran las registradas y se puede
        reintentar; si no desea reintentar, se cancela la operacion.
        """
        while True:
            nombre = leer_texto("  Nombre del cliente       : ", "nombre del cliente")
            try:
                return self._gestor_contrapartes.buscar_por_nombre(nombre)
            except NoEncontradoError:
                mostrar_error(
                    "La contraparte no esta registrada. Pida al administrador que la "
                    "registre (menu de administracion, opcion 1)."
                )
                registradas = self._gestor_contrapartes.listar()
                if registradas:
                    print("\n  Contrapartes registradas:")
                    for registrada in registradas:
                        print(f"   - {registrada.nombre} (RUC {registrada.ruc})")
                print()
                if not confirmar("Desea intentar con otro nombre?"):
                    raise

    def _crear_operacion(self, tipo: str, **datos) -> Operacion:
        "Crea la operacion con la fabrica y la valida; si falla, libera el ID."
        operacion = self._fabrica.crear_operacion(tipo, **datos)
        try:
            operacion.validar_datos()
        except Exception:
            self._fabrica.revertir_id(operacion)
            raise
        return operacion

    def _confirmar_y_registrar(self, operacion: Operacion) -> None:
        if not confirmar("Desea guardar la operacion?"):
            self._fabrica.revertir_id(operacion)
            print("\n  Registro cancelado.")
            pausa()
            return
        try:
            self._gestor_operaciones.registrar(operacion)
        except Exception:
            self._fabrica.revertir_id(operacion)
            raise
        print(f"\n  Operacion registrada: {operacion.id_operacion}")
        pausa()

    @staticmethod
    def _mostrar_resultado_forward(operacion: Forward) -> None:
        tc_forward = operacion.calcular_tc_forward()
        print(f"\n{SUBRAYADO}")
        print(f"  ID asignado              : {operacion.id_operacion}")
        print(f"  Puntos forward           : {operacion.calcular_puntos_forward():.4f}")
        print(f"  Tipo de cambio forward   : {tc_forward:.4f}")
        print(f"  Valor de la operacion    : {operacion.monto * tc_forward:,.2f} PEN")
        print(f"  Resultado estimado (PEN) : {operacion.calcular_resultado():,.2f}")
        print(SUBRAYADO)

    @staticmethod
    def _mostrar_resultado_ndf(operacion: NDF) -> None:
        diferencia = operacion.calcular_resultado()
        print(f"\n{SUBRAYADO}")
        print(f"  ID asignado              : {operacion.id_operacion}")
        print(f"  Diferencia (PEN)         : {diferencia:,.2f}")
        if diferencia >= 0:
            print(f"  Liquidacion por diferencia a favor del cliente: {diferencia:,.2f}")
        else:
            print(f"  Liquidacion por diferencia a favor de la mesa : {abs(diferencia):,.2f}")
        print(SUBRAYADO)

    def _imprimir_detalle_especifico(self, operacion: Operacion) -> None:
        if isinstance(operacion, Forward):
            print(f"  Con entrega         : {'Si' if operacion.con_entrega else 'No'}")
            print(f"  Dias al vencimiento : {operacion.dias}")
            print(f"  Puntos forward      : {operacion.calcular_puntos_forward():.4f}")
            print(f"  TC forward          : {operacion.calcular_tc_forward():.4f}")
            print(f"  Resultado estimado  : {operacion.calcular_resultado():,.2f} PEN")
        elif isinstance(operacion, NDF):
            print(f"  Fecha de fixing     : {operacion.fecha_fixing}")
            print(f"  TC fixing           : {operacion.tc_fixing:.4f}")
            print(f"  Liquidacion         : {operacion.calcular_liquidacion():,.2f} PEN")

    def _leer_tipo_operacion(self) -> str:
        while True:
            tipo = leer_texto("  Tipo de operacion        : ", "tipo de operacion")
            if tipo.lower() in ("forward", "fwd"):
                return "Forward"
            if tipo.lower() in ("ndf", "non-deliverable forward"):
                return "NDF"
            print("  El tipo debe ser Forward o NDF.")

    def _leer_dias(self) -> int:
        while True:
            try:
                dias = int(input("  Dias al vencimiento      : ").strip())
                if dias <= 0:
                    print("  Los dias deben ser mayores a cero.")
                    continue
                return dias
            except ValueError:
                print("  Ingrese un numero entero.")

    @staticmethod
    def _dias_entre(fecha_inicio: str, fecha_fin: str) -> int:
        inicio = datetime.strptime(fecha_inicio, "%d/%m/%Y")
        fin = datetime.strptime(fecha_fin, "%d/%m/%Y")
        dias = (fin - inicio).days
        if dias <= 0:
            raise ValueError("La fecha de vencimiento debe ser posterior a la fecha de operacion.")
        return dias
