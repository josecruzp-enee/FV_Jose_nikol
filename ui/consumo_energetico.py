from __future__ import annotations

from typing import List, Tuple, Dict
import streamlit as st


_MESES = ["Ene", "Feb", "Mar", "Abr", "May", "Jun", "Jul", "Ago", "Sep", "Oct", "Nov", "Dic"]


# ======================================================
# PERFIL HORARIO BASE EN kW
# ======================================================

from typing import Dict

from typing import Dict


from typing import Dict


def obtener_perfil_kw_24h() -> Dict[int, float]:
    """
    Perfil horario estimado de consumo para el sistema de recirculación
    de piscinas.

    Características:
    - Tres bombas de recirculación.
    - Potencia eléctrica estimada por bomba: 2.63 kW.
    - Potencia total simultánea: 7.89 kW.
    - Operación continua durante 8 horas al día.
    - Horario de operación: 10:00 a. m. a 6:00 p. m.
    - Fuera del horario de recirculación las bombas permanecen apagadas.

    Consumo aproximado:
    - Potencia durante operación: 7.89 kW
    - Horas de operación diaria: 8 h
    - Energía diaria: 63.12 kWh
    - Energía mensual objetivo: 1,893.60 kWh
    - Mes de referencia: 30 días
    - Demanda máxima estimada: 7.89 kW

    Nota:
    Cada valor representa la potencia promedio durante una hora.
    Las horas 10 a 17 representan las ocho horas completas de operación.
    A las 18:00 las bombas se consideran apagadas.
    """

    return {
        0: 0.00,
        1: 0.00,
        2: 0.00,
        3: 0.00,
        4: 0.00,
        5: 0.00,
        6: 0.00,
        7: 0.00,
        8: 0.00,
        9: 7.89,
        10: 7.89,
        11: 7.89,
        12: 7.89,
        13: 7.89,
        14: 7.89,
        15: 7.89,
        16: 7.89,
        17: 0.00,
        18: 0.00,
        19: 0.00,
        20: 0.00,
        21: 0.00,
        22: 0.00,
        23: 0.00,
    }


def obtener_perfil_kw_24h() -> Dict[int, float]:
    """
    Perfil horario estimado de consumo para sistema de aire acondicionado
    residencial con equipos inverter.

    Equipos:
    - Tres aires inverter de 12,000 BTU/h.
      Potencia nominal estimada por equipo: 1.00 kW.
      Factor de utilización considerado: 0.65.
      Potencia promedio por equipo: 0.65 kW.
      Potencia promedio conjunta estimada: 1.95 kW.
      Horario: 7:00 p. m. a 6:00 a. m.

    - Un aire inverter de 24,000 BTU/h para sala.
      Potencia nominal estimada: 2.00 kW.
      Factor de utilización considerado: 0.80.
      Potencia promedio estimada: 1.60 kW.
      Horario: 6:00 p. m. a 10:00 p. m.

    Perfil:
    - 00:00 a 06:00 -> 1.95 kW
    - 06:00 a 18:00 -> 0.00 kW
    - 18:00 a 19:00 -> 1.60 kW
    - 19:00 a 22:00 -> 3.55 kW
    - 22:00 a 24:00 -> 1.95 kW

    Energía diaria aproximada:
    - Dormitorios:
      1.95 kW x 11 h = 21.45 kWh/día.
    - Sala:
      1.60 kW x 4 h = 6.40 kWh/día.
    - Energía total:
      27.85 kWh/día.

    Energía mensual aproximada:
    - 27.85 kWh/día x 30 días = 835.50 kWh/mes.

    Energía anual aproximada:
    - 27.85 kWh/día x 365 días = 10,165.25 kWh/año.

    Demanda máxima promedio estimada:
    - 3.55 kW.

    Nota:
    El perfil representa potencia promedio horaria estimada y considera
    la modulación de los equipos inverter mediante factores de utilización.
    No representa la potencia máxima instantánea de los equipos.
    """

    return {
        0: 1.95,
        1: 1.95,
        2: 1.95,
        3: 1.95,
        4: 1.95,
        5: 1.95,
        6: 0.00,
        7: 0.00,
        8: 0.00,
        9: 0.00,
        10: 0.00,
        11: 0.00,
        12: 0.00,
        13: 0.00,
        14: 0.00,
        15: 0.00,
        16: 0.00,
        17: 0.00,
        18: 1.60,
        19: 3.55,
        20: 3.55,
        21: 3.55,
        22: 1.95,
        23: 1.95,
    }

def obtener_perfil_kw_24h() -> Dict[int, float]:
    """
    Perfil horario estimado de consumo para vivienda residencial
    de consumo eléctrico alto.

    Escenario de referencia:
    - Factura mensual informada: aproximadamente L 8,500.
    - Consumo mensual adoptado para simulación: 1,250 kWh/mes.
    - Mes de referencia: 30 días.
    - Energía diaria objetivo: 41.67 kWh/día.

    Criterio del perfil:
    - Existe una carga base permanente durante las 24 horas.
    - Durante la madrugada se considera uso de aire acondicionado
      en dormitorios y cargas permanentes de la vivienda.
    - En la mañana aumenta el consumo por actividad doméstica.
    - Durante las horas solares se considera consumo residencial
      normal y uso parcial de aire acondicionado en sala, cocina
      o alguna habitación.
    - El mayor consumo ocurre entre las 18:00 y 22:00 por la
      coincidencia de climatización, cocina, iluminación,
      entretenimiento y otras cargas residenciales.
    - Después de las 22:00 disminuyen las cargas generales,
      permaneciendo principalmente climatización de dormitorios
      y cargas permanentes.

    Perfil horario aproximado:
    - 00:00 a 06:00 -> carga nocturna con climatización.
    - 06:00 a 09:00 -> actividad residencial matutina.
    - 09:00 a 18:00 -> consumo diurno con climatización parcial.
    - 18:00 a 22:00 -> período de mayor demanda residencial.
    - 22:00 a 24:00 -> reducción de cargas y climatización nocturna.

    Energía diaria:
    - 41.67 kWh/día.

    Energía mensual:
    - 41.67 kWh/día x 30 días = 1,250 kWh/mes.

    Energía anual equivalente:
    - 41.67 kWh/día x 365 días ≈ 15,208 kWh/año.

    Demanda máxima promedio horaria estimada:
    - 2.55 kW.

    Nota:
    Este perfil es una curva sintética de referencia construida
    a partir del consumo mensual estimado. No corresponde a una
    medición horaria real de la vivienda. Deberá sustituirse o
    calibrarse cuando se disponga de mediciones de campo o de
    información detallada sobre los equipos y horarios de uso.

    Cada valor representa la potencia promedio durante una hora.
    La suma de los 24 valores es igual a 41.67 kWh/día.
    """

    return {
        0: 1.75,
        1: 1.60,
        2: 1.50,
        3: 1.45,
        4: 1.40,
        5: 1.45,
        6: 1.55,
        7: 1.70,
        8: 1.45,
        9: 1.30,
        10: 1.35,
        11: 1.50,
        12: 1.75,
        13: 1.90,
        14: 1.95,
        15: 1.90,
        16: 1.75,
        17: 1.70,
        18: 2.05,
        19: 2.40,
        20: 2.55,
        21: 2.45,
        22: 2.10,
        23: 1.82,
    }

def obtener_perfil_kw_24h() -> Dict[int, float]:
    """
    Perfil horario estimado de consumo eléctrico para establecimiento
    comercial con sistema de climatización de alta capacidad.

    Equipos:
    - Cinco aires acondicionados de 5 toneladas de refrigeración.
    - Capacidad individual: 60,000 BTU/h.
    - Capacidad total instalada: 300,000 BTU/h.
    - Capacidad total de refrigeración: 25 TR.
    - EER supuesto: 12 BTU/Wh.
    - Potencia eléctrica nominal estimada por equipo: 5.00 kW.
    - Potencia eléctrica total instalada: 25.00 kW.
    - Factor de utilización promedio diario: 75 %.

    Horario de operación:
    - Apertura: 8:30 a. m.
    - Cierre: 8:00 p. m.
    - Tiempo de operación diaria: 11.50 horas.
    - Días de operación mensual considerados: 30 días.

    Criterio del perfil:
    - Durante la madrugada y primeras horas de la mañana los
      equipos de climatización permanecen apagados.

    - Entre las 08:30 y 09:00 se considera el encendido de los
      equipos y el inicio del proceso de enfriamiento del local.
      Se considera únicamente media hora de operación dentro
      del intervalo horario de las 08:00 a las 09:00.

    - Entre las 09:00 y 10:00 se considera una demanda elevada
      debido a la carga térmica acumulada durante el período
      de inactividad del sistema de climatización.

    - Entre las 10:00 y 12:00 se considera una estabilización
      de la temperatura interior del establecimiento.

    - Entre las 12:00 y 16:00 se incrementa progresivamente
      la demanda eléctrica debido al aumento de la temperatura
      exterior, radiación solar, ocupación del establecimiento
      e infiltraciones de aire por apertura de puertas.

    - Entre las 15:00 y 17:00 se considera el período de mayor
      demanda térmica sostenida del establecimiento.

    - Entre las 17:00 y 20:00 disminuye progresivamente la
      demanda de climatización debido a la reducción de la
      radiación solar y temperatura exterior.

    - A partir de las 20:00 se considera el apagado total
      de los equipos de climatización.

    Parámetros energéticos:
    - Potencia eléctrica instalada: 25.00 kW.
    - Potencia promedio durante operación: 18.75 kW.
    - Demanda máxima promedio horaria: 21.00 kW.
    - Factor de utilización promedio: 75 %.
    - Horas equivalentes a plena carga: 8.625 h/día.

    Energía diaria:
    - 25.00 kW x 11.50 h x 0.75 = 215.625 kWh/día.

    Energía mensual:
    - 215.625 kWh/día x 30 días = 6,468.75 kWh/mes.

    Energía anual:
    - 215.625 kWh/día x 365 días = 78,703.13 kWh/año.

    Nota:
    Este perfil corresponde exclusivamente al consumo eléctrico
    estimado del sistema de climatización del establecimiento.

    No incluye iluminación, tomacorrientes, equipos electrónicos,
    refrigeración comercial ni otras cargas auxiliares.

    La curva es sintética y se utiliza para la evaluación
    preliminar de sistemas fotovoltaicos de autoconsumo.

    Los valores deberán calibrarse mediante información de placa,
    registros de facturación eléctrica o mediciones de campo.

    Cada valor representa la potencia promedio durante una hora.
    La suma de los 24 valores equivale a 215.625 kWh/día.
    """

    return {
        0: 0.00,
        1: 0.00,
        2: 0.00,
        3: 0.00,
        4: 0.00,
        5: 0.00,
        6: 0.00,
        7: 0.00,
        8: 10.625,
        9: 20.00,
        10: 17.00,
        11: 17.00,
        12: 18.00,
        13: 19.00,
        14: 20.00,
        15: 21.00,
        16: 21.00,
        17: 19.00,
        18: 17.00,
        19: 16.00,
        20: 0.00,
        21: 0.00,
        22: 0.00,
        23: 0.00,
    }

# ======================================================
# VALIDACIONES PERFIL HORARIO
# ======================================================

def validar_perfil_kw_24h(perfil_kw_24h: Dict[int, float]) -> None:
    """
    Valida perfil horario técnico en kW.
    """

    if not isinstance(perfil_kw_24h, dict):
        raise TypeError("El perfil horario debe ser un diccionario {hora: kW}.")

    if set(perfil_kw_24h.keys()) != set(range(24)):
        raise ValueError("El perfil horario debe contener exactamente las horas 0 a 23.")

    if any(valor < 0 for valor in perfil_kw_24h.values()):
        raise ValueError("El perfil horario en kW no puede contener valores negativos.")


# ======================================================
# CÁLCULOS PERFIL HORARIO
# ======================================================

def calcular_resumen_perfil_kw_24h(
    perfil_kw_24h: Dict[int, float],
    consumo_mensual_referencia_kwh: float,
    dias_mes: int = 30,
) -> Dict[str, float]:
    """
    Calcula energía diaria, energía mensual estimada y consistencia
    contra el consumo mensual financiero de referencia.
    """

    validar_perfil_kw_24h(perfil_kw_24h)

    consumo_diario_kwh = sum(perfil_kw_24h.values())
    consumo_mensual_estimado_kwh = consumo_diario_kwh * dias_mes

    demanda_promedio_kw = consumo_diario_kwh / 24 if consumo_diario_kwh > 0 else 0.0
    demanda_maxima_kw = max(perfil_kw_24h.values()) if perfil_kw_24h else 0.0

    factor_carga = (
        demanda_promedio_kw / demanda_maxima_kw
        if demanda_maxima_kw > 0
        else 0.0
    )

    diferencia_kwh = consumo_mensual_estimado_kwh - consumo_mensual_referencia_kwh

    diferencia_pct = (
        diferencia_kwh / consumo_mensual_referencia_kwh * 100
        if consumo_mensual_referencia_kwh > 0
        else 0.0
    )

    return {
        "consumo_diario_kwh": consumo_diario_kwh,
        "consumo_mensual_estimado_kwh": consumo_mensual_estimado_kwh,
        "consumo_mensual_referencia_kwh": consumo_mensual_referencia_kwh,
        "diferencia_kwh": diferencia_kwh,
        "diferencia_pct": diferencia_pct,
        "demanda_promedio_kw": demanda_promedio_kw,
        "demanda_maxima_kw": demanda_maxima_kw,
        "factor_carga": factor_carga,
    }


def construir_consumo_horario_24h_kwh(
    perfil_kw_24h: Dict[int, float],
) -> Dict[int, float]:
    """
    Convierte perfil en kW promedio horario a energía horaria kWh.

    Como cada intervalo es de 1 hora:
    kW promedio = kWh del intervalo.
    """

    validar_perfil_kw_24h(perfil_kw_24h)

    return {
        hora: float(kw)
        for hora, kw in perfil_kw_24h.items()
    }


# ======================================================
# UI - PERFIL HORARIO
# ======================================================

def render_perfil_horario_tecnico(
    *,
    promedio_mensual: float,
) -> Tuple[Dict[int, float], Dict[int, float], Dict[str, float]]:
    """
    Renderiza la sección de perfil horario técnico.

    Retorna:
    - perfil_kw_24h
    - consumo_horario_24h_kwh
    - resumen_perfil
    """

    sf = st.session_state

    st.markdown("### Perfil horario técnico")

    st.caption(
        "Ingrese la potencia promedio estimada por hora. "
        "Cada valor en kW equivale al consumo de esa hora en kWh."
    )

    sf.setdefault("perfil_kw_24h", obtener_perfil_kw_24h())

    perfil_kw_24h = dict(sf["perfil_kw_24h"])

    cols_horas = st.columns(4)

    for hora in range(24):
        with cols_horas[hora % 4]:

            key = f"perfil_kw_hora_{hora}"

            if key not in sf:
                sf[key] = float(perfil_kw_24h.get(hora, 0.0))

            valor_kw = st.number_input(
                f"{hora:02d}:00 kW",
                key=key,
                min_value=0.0,
                step=0.5,
                format="%.2f",
            )

            perfil_kw_24h[hora] = float(valor_kw)

    sf["perfil_kw_24h"] = perfil_kw_24h

    consumo_horario_24h_kwh = construir_consumo_horario_24h_kwh(
        perfil_kw_24h=perfil_kw_24h,
    )

    resumen_perfil = calcular_resumen_perfil_kw_24h(
        perfil_kw_24h=perfil_kw_24h,
        consumo_mensual_referencia_kwh=promedio_mensual,
        dias_mes=30,
    )

    st.write(
        f"**Consumo diario estimado por perfil horario:** "
        f"{resumen_perfil['consumo_diario_kwh']:.2f} kWh/día"
    )

    st.write(
        f"**Consumo mensual estimado por perfil horario:** "
        f"{resumen_perfil['consumo_mensual_estimado_kwh']:.2f} kWh/mes"
    )

    st.write(
        f"**Consumo mensual financiero de referencia:** "
        f"{resumen_perfil['consumo_mensual_referencia_kwh']:.2f} kWh/mes"
    )

    st.write(
        f"**Diferencia:** "
        f"{resumen_perfil['diferencia_kwh']:.2f} kWh "
        f"({resumen_perfil['diferencia_pct']:.2f}%)"
    )

    st.write(
        f"**Demanda máxima horaria estimada:** "
        f"{resumen_perfil['demanda_maxima_kw']:.2f} kW"
    )

    st.write(
        f"**Factor de carga diario estimado:** "
        f"{resumen_perfil['factor_carga']:.2f}"
    )

    if abs(resumen_perfil["diferencia_pct"]) > 10:
        st.warning(
            "El perfil horario no es consistente con el consumo mensual. "
            "Revise los kW horarios o el consumo mensual ingresado."
        )
    else:
        st.success(
            "El perfil horario es razonablemente consistente con el consumo mensual."
        )

    with st.expander("Ver tabla del perfil horario"):
        st.dataframe(
            [
                {
                    "Hora": hora,
                    "Potencia promedio kW": perfil_kw_24h[hora],
                    "Energía horaria kWh": consumo_horario_24h_kwh[hora],
                }
                for hora in range(24)
            ],
            use_container_width=True,
        )

    return perfil_kw_24h, consumo_horario_24h_kwh, resumen_perfil


# ======================================================
# UI PRINCIPAL
# ======================================================

def render(ctx) -> None:
    """
    Paso 2: Captura consumo mensual, tarifa, cargos fijos
    y perfil horario técnico de consumo.

    Mantiene compatibilidad con variables previas:
    - ctx.consumo
    - ctx.consumo_12m
    - ctx.tarifa_energia
    - ctx.cargos_fijos
    """

    st.markdown("### Consumo energético")

    sf = st.session_state

    # ------------------------------------------------------
    # VALORES POR DEFECTO (SOLO PRIMERA VEZ)
    # ------------------------------------------------------
    sf.setdefault("kwh_12m", [1250] * 12)
    sf.setdefault("cargos_fijos_L_mes", 250.0)
    sf.setdefault("tarifa_energia_L_kwh", 5.50)

    consumo = {
        "kwh_12m": list(sf["kwh_12m"]),
        "cargos_fijos_L_mes": sf["cargos_fijos_L_mes"],
        "tarifa_energia_L_kwh": sf["tarifa_energia_L_kwh"],
        "fuente": "manual",
    }

    # ------------------------------------------------------
    # INPUTS MESES (3 COLUMNAS)
    # ------------------------------------------------------
    n_cols = 3
    cols = st.columns(n_cols)

    for i, mes in enumerate(_MESES):
        with cols[i % n_cols]:

            key = f"kwh_{i}"

            if key not in sf:
                sf[key] = consumo["kwh_12m"][i]

            val = st.number_input(
                f"{mes} (kWh)",
                key=key,
                min_value=0.0,
                step=0.1,
                format="%.2f",
            )

            consumo["kwh_12m"][i] = float(val)

    # ------------------------------------------------------
    # TARIFAS Y CARGOS
    # ------------------------------------------------------
    c1, c2 = st.columns(2)

    with c1:
        cargos = st.number_input(
            "Cargos fijos L/Mes",
            key="cargos_fijos_L_mes",
            min_value=0.0,
            step=1.0,
        )

    with c2:
        tarifa = st.number_input(
            "Tarifa energía L/kWh",
            key="tarifa_energia_L_kwh",
            min_value=0.0,
            step=0.01,
        )

    consumo["cargos_fijos_L_mes"] = float(cargos)
    consumo["tarifa_energia_L_kwh"] = float(tarifa)

    # ------------------------------------------------------
    # TOTALES FINANCIEROS
    # ------------------------------------------------------
    total_anual = sum(consumo["kwh_12m"])
    promedio_mensual = total_anual / 12 if total_anual > 0 else 0.0

    st.write(f"**Consumo anual total:** {total_anual:.2f} kWh")
    st.write(f"**Consumo promedio mensual:** {promedio_mensual:.2f} kWh")

    # ------------------------------------------------------
    # PERFIL HORARIO TÉCNICO
    # ------------------------------------------------------
    perfil_kw_24h, consumo_horario_24h_kwh, resumen_perfil = render_perfil_horario_tecnico(
        promedio_mensual=promedio_mensual,
    )

    # ------------------------------------------------------
    # GUARDAR EN CONTEXTO
    # ------------------------------------------------------
    ctx.consumo = consumo

    # Variables previas del sistema
    ctx.consumo_12m = consumo["kwh_12m"]
    ctx.tarifa_energia = consumo["tarifa_energia_L_kwh"]
    ctx.cargos_fijos = consumo["cargos_fijos_L_mes"]

    # Nuevas variables técnicas
    ctx.perfil_kw_24h = perfil_kw_24h
    ctx.consumo_horario_24h_kwh = consumo_horario_24h_kwh
    ctx.resumen_perfil_consumo = resumen_perfil


# ======================================================
# VALIDACIÓN
# ======================================================

def validar(ctx) -> Tuple[bool, List[str]]:
    """
    Valida que se hayan ingresado los 12 meses,
    al menos un consumo positivo y un perfil horario técnico válido.
    """

    errores: List[str] = []

    consumo = getattr(ctx, "consumo", {})
    kwh = consumo.get("kwh_12m", [])

    if len(kwh) != 12:
        errores.append("Debe ingresar consumo para los 12 meses.")

    if any(x < 0 for x in kwh):
        errores.append("No se permiten valores negativos.")

    if sum(kwh) <= 0:
        errores.append("Al menos un mes debe tener consumo > 0.")

    perfil_kw_24h = getattr(ctx, "perfil_kw_24h", {})

    try:
        validar_perfil_kw_24h(perfil_kw_24h)
    except Exception as exc:
        errores.append(str(exc))

    consumo_horario_24h_kwh = getattr(ctx, "consumo_horario_24h_kwh", {})

    if len(consumo_horario_24h_kwh) != 24:
        errores.append("El consumo horario técnico debe contener 24 horas.")

    if any(valor < 0 for valor in consumo_horario_24h_kwh.values()):
        errores.append("El consumo horario técnico no puede tener valores negativos.")

    return len(errores) == 0, errores
