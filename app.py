from html import escape

import streamlit as st


st.set_page_config(
    page_title="GEM Venture Planner",
    page_icon="GEM",
    layout="wide",
    initial_sidebar_state="collapsed",
)


GEM_INDICATORS = [
    ("TEA", "29,63%", "Actividad emprendedora temprana"),
    ("Negocios establecidos", "6,52%", "Consolidación empresarial"),
    ("Intención de emprender", "42,5%", "Potencial emprendedor"),
]

SECTORS = ["Comercio", "Servicios", "Tecnología", "Alimentos", "Manufactura", "Otro"]
STAGES = ["Idea", "Validación", "Ya vendo", "Negocio en crecimiento"]
CHANNELS = ["Redes sociales", "WhatsApp", "Local físico", "Web", "Marketplace", "Referidos"]
FORMALIZATION = ["No formalizado", "En proceso", "Formalizado"]
LEVELS = ["Bajo", "Medio", "Alto"]
TEAM_OPTIONS = ["Solo fundador", "2-3 personas", "4 o más personas"]

GENERAL_RECOMMENDATIONS = [
    {
        "problem": "El negocio necesita sostener disciplina financiera.",
        "action": "Mantener control financiero mensual.",
        "impact": "Detectar cambios en costos, margen y caja antes de que se vuelvan críticos.",
    },
    {
        "problem": "El crecimiento requiere foco de corto plazo.",
        "action": "Definir una meta de crecimiento para los próximos 30 días.",
        "impact": "Alinear decisiones comerciales y operativas hacia un resultado medible.",
    },
    {
        "problem": "La operación debe depender menos de la memoria del equipo.",
        "action": "Documentar procesos y tareas clave.",
        "impact": "Facilitar delegación, continuidad y mejora operativa.",
    },
    {
        "problem": "El negocio puede ampliar sus oportunidades comerciales.",
        "action": "Buscar nuevos canales de venta.",
        "impact": "Reducir dependencia de un solo canal y abrir nuevas fuentes de clientes.",
    },
    {
        "problem": "La consolidación necesita seguimiento frecuente.",
        "action": "Monitorear ventas y clientes semanalmente.",
        "impact": "Identificar tendencias temprano y ajustar acciones comerciales a tiempo.",
    },
]


def inject_styles():
    """Personaliza Streamlit sin introducir bloques HTML visibles."""
    st.markdown(
        """
        <style>
            :root {
                --gem-bg: #f4f7fb;
                --gem-ink: #122033;
                --gem-muted: #667085;
                --gem-blue: #2563eb;
                --gem-green: #059669;
                --gem-amber: #d97706;
                --gem-red: #dc2626;
                --gem-border: rgba(18, 32, 51, .10);
                --gem-card: rgba(255, 255, 255, .78);
            }

            .stApp {
                background:
                    radial-gradient(circle at 10% 0%, rgba(37, 99, 235, .16), transparent 28rem),
                    radial-gradient(circle at 95% 10%, rgba(5, 150, 105, .12), transparent 24rem),
                    linear-gradient(145deg, #f4f7fb 0%, #ffffff 46%, #edf7f3 100%);
                color: var(--gem-ink);
            }

            .block-container {
                max-width: 1160px;
                padding-top: 1.4rem;
                padding-bottom: 2rem;
            }

            [data-testid="stVerticalBlockBorderWrapper"],
            [data-testid="stMetric"] {
                border: 1px solid var(--gem-border);
                background: var(--gem-card);
                backdrop-filter: blur(18px);
                -webkit-backdrop-filter: blur(18px);
                box-shadow: 0 18px 48px rgba(18, 32, 51, .08);
            }

            [data-testid="stVerticalBlockBorderWrapper"] {
                border-radius: 8px;
            }

            [data-testid="stMetric"] {
                min-height: 126px;
                border-radius: 8px;
                padding: 1rem;
            }

            [data-testid="stMetricLabel"] {
                color: var(--gem-muted);
                font-weight: 800;
            }

            [data-testid="stMetricLabel"] div,
            [data-testid="stMetricValue"] div {
                white-space: normal;
                overflow: visible;
                text-overflow: clip;
            }

            [data-testid="stMetricValue"] {
                color: var(--gem-ink);
                font-weight: 950;
            }

            h1 {
                letter-spacing: 0;
                font-size: clamp(2.4rem, 7vw, 4.8rem);
                line-height: .96;
                margin-bottom: .35rem;
            }

            h2, h3 {
                letter-spacing: 0;
            }

            .stButton button,
            .stDownloadButton button {
                width: 100%;
                min-height: 3rem;
                border: 0;
                border-radius: 8px;
                color: #ffffff;
                background: linear-gradient(135deg, var(--gem-blue), var(--gem-green));
                font-weight: 900;
                box-shadow: 0 16px 34px rgba(37, 99, 235, .22);
            }

            .stProgress > div > div > div > div {
                background: linear-gradient(90deg, var(--gem-blue), var(--gem-green));
            }

            div[data-testid="stCaptionContainer"] {
                color: var(--gem-muted);
            }

            .executive-card,
            .result-grid,
            .component-grid {
                width: 100%;
            }

            .executive-card {
                border: 1px solid var(--gem-border);
                border-radius: 8px;
                padding: 1.1rem;
                background: var(--gem-card);
                box-shadow: 0 18px 48px rgba(18, 32, 51, .08);
                margin-bottom: 1rem;
            }

            .executive-card h3 {
                margin: 0 0 .7rem;
                font-size: 1.25rem;
            }

            .summary-grid {
                display: grid;
                grid-template-columns: repeat(2, minmax(0, 1fr));
                gap: .75rem;
            }

            .summary-item,
            .result-card,
            .component-card {
                border: 1px solid rgba(18, 32, 51, .08);
                border-radius: 8px;
                background: rgba(255, 255, 255, .64);
            }

            .summary-item {
                padding: .85rem;
            }

            .summary-label,
            .result-label,
            .component-label {
                color: var(--gem-muted);
                font-size: .86rem;
                font-weight: 850;
                line-height: 1.25;
                white-space: normal;
                overflow: visible;
                text-overflow: clip;
            }

            .summary-value {
                color: var(--gem-ink);
                font-size: 1.02rem;
                font-weight: 950;
                line-height: 1.25;
                margin-top: .25rem;
                white-space: normal;
            }

            .summary-note {
                color: #34465c;
                margin-top: .9rem;
                line-height: 1.5;
            }

            .result-grid {
                display: grid;
                grid-template-columns: repeat(2, minmax(0, 1fr));
                gap: .75rem;
                margin: .7rem 0 1rem;
            }

            .result-card {
                padding: .95rem;
                min-height: 108px;
            }

            .result-value {
                color: var(--gem-ink);
                font-size: clamp(1.35rem, 4vw, 2rem);
                font-weight: 950;
                line-height: 1.1;
                margin-top: .35rem;
                white-space: normal;
                overflow-wrap: anywhere;
            }

            .component-grid {
                display: grid;
                grid-template-columns: repeat(4, minmax(0, 1fr));
                gap: .75rem;
                margin-bottom: 1rem;
            }

            .component-card {
                padding: .85rem;
            }

            .component-value {
                color: var(--gem-ink);
                font-size: 1.35rem;
                font-weight: 950;
                margin-top: .25rem;
            }

            @media (max-width: 720px) {
                .block-container {
                    padding-left: .9rem;
                    padding-right: .9rem;
                }

                [data-testid="stMetric"] {
                    min-height: 108px;
                }

                .summary-grid,
                .result-grid,
                .component-grid {
                    grid-template-columns: 1fr;
                }
            }

            @media (min-width: 721px) and (max-width: 980px) {
                .component-grid {
                    grid-template-columns: repeat(2, minmax(0, 1fr));
                }
            }
        </style>
        """,
        unsafe_allow_html=True,
    )


def money(value):
    return f"${value:,.2f}"


def percent(value):
    return f"{value:.1f}%"


def score_from_range(value, target):
    if target <= 0:
        return 0
    return min(100, round((value / target) * 100))


def calculate_survival_months(capital, costs, utility):
    if utility < 0:
        monthly_gap = abs(utility)
        return capital / monthly_gap if monthly_gap > 0 else 0
    if costs > 0:
        return capital / costs
    return 12 if capital > 0 else 0


def calculate_score(data):
    sales_score = score_from_range(data["sales"], 2500)

    if data["sales"] <= 0:
        margin_score = 0
    else:
        margin = data["utility"] / data["sales"]
        margin_score = max(0, min(100, round((margin / 0.30) * 100)))

    capital_score = min(100, round((data["survival_months"] / 6) * 100))
    clients_score = score_from_range(data["clients"], 80)
    formalization_score = {
        "No formalizado": 20,
        "En proceso": 60,
        "Formalizado": 100,
    }[data["formalization"]]
    finance_score = {"Bajo": 25, "Medio": 65, "Alto": 100}[data["finance_control"]]
    digital_score = {"Bajo": 25, "Medio": 65, "Alto": 100}[data["digital_use"]]
    team_score = {
        "Solo fundador": 35,
        "2-3 personas": 75,
        "4 o más personas": 100,
    }[data["team"]]

    score = (
        sales_score * 0.18
        + margin_score * 0.16
        + capital_score * 0.14
        + clients_score * 0.12
        + formalization_score * 0.12
        + finance_score * 0.12
        + digital_score * 0.10
        + team_score * 0.06
    )

    components = {
        "Ventas": sales_score,
        "Margen": margin_score,
        "Capital": capital_score,
        "Clientes": clients_score,
        "Formalización": formalization_score,
        "Finanzas": finance_score,
        "Uso digital": digital_score,
        "Equipo": team_score,
    }
    return round(score), components


def get_level(score):
    if score <= 49:
        return "Vulnerable", "Necesita fortalecer bases financieras y comerciales."
    if score <= 74:
        return "En construcción", "Tiene señales positivas, pero aún requiere estructura."
    return "Alto potencial", "Cuenta con condiciones sólidas para consolidarse."


def get_primary_opportunity(data, components):
    strongest_component = max(components, key=components.get)
    if data["utility"] > 0 and data["margin"] >= 0.20:
        return "El negocio ya genera margen positivo; puede reinvertir en crecimiento."
    if strongest_component == "Formalización":
        return "La formalización puede abrir puertas a clientes, alianzas y financiamiento."
    if strongest_component == "Uso digital":
        return "El canal digital puede convertirse en una fuente constante de demanda."
    if strongest_component == "Clientes":
        return "La base de clientes puede usarse para recompra, referidos y expansión."
    return f"{strongest_component} es la capacidad más fuerte para impulsar la consolidación."


def render_executive_summary(score, level, level_message, recommendations, opportunity):
    principal_risk = recommendations[0]["problem"]
    st.markdown(
        f"""
        <div class="executive-card">
            <h3>Resumen Ejecutivo</h3>
            <div class="summary-grid">
                <div class="summary-item">
                    <div class="summary-label">Potencial de consolidación</div>
                    <div class="summary-value">{score}/100</div>
                </div>
                <div class="summary-item">
                    <div class="summary-label">Estado actual</div>
                    <div class="summary-value">{escape(level)}</div>
                </div>
                <div class="summary-item">
                    <div class="summary-label">Principal riesgo</div>
                    <div class="summary-value">{escape(principal_risk)}</div>
                </div>
                <div class="summary-item">
                    <div class="summary-label">Principal oportunidad</div>
                    <div class="summary-value">{escape(opportunity)}</div>
                </div>
            </div>
            <div class="summary-note">
                {escape(level_message)} El score combina ventas, margen, capital, clientes,
                formalización, control financiero, uso digital y equipo para estimar qué tan
                preparado está el emprendimiento para sostenerse y crecer.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_result_cards(utility, margin_text, survival_months, score, level):
    cards = [
        ("Utilidad mensual", money(utility)),
        ("Margen estimado", margin_text),
        ("Meses que podría operar", f"{survival_months:.1f} meses"),
        ("Potencial de consolidación", f"{score}/100"),
        ("Estado actual", level),
    ]
    items = "".join(
        "<div class='result-card'>"
        f"<div class='result-label'>{escape(label)}</div>"
        f"<div class='result-value'>{escape(value)}</div>"
        "</div>"
        for label, value in cards
    )
    st.markdown(f"<div class='result-grid'>{items}</div>", unsafe_allow_html=True)


def render_component_cards(components):
    items = "".join(
        "<div class='component-card'>"
        f"<div class='component-label'>{escape(label)}</div>"
        f"<div class='component-value'>{value}/100</div>"
        "</div>"
        for label, value in components.items()
    )
    st.markdown(f"<div class='component-grid'>{items}</div>", unsafe_allow_html=True)


def build_recommendations(data):
    recommendations = []

    def add(problem, action, impact):
        recommendations.append(
            {"problem": problem, "action": action, "impact": impact}
        )

    if data["utility"] < 0:
        add(
            "La utilidad mensual es negativa.",
            "Reduce costos críticos o ajusta precios durante los próximos 30 días.",
            "Recuperar margen y extender la vida financiera del negocio.",
        )

    if data["formalization"] != "Formalizado":
        add(
            "La formalización todavía no está completa.",
            "Inicia una ruta simple de formalización: facturación, permisos y obligaciones.",
            "Acceder a clientes más grandes, alianzas y financiamiento.",
        )

    if data["digital_use"] == "Bajo":
        add(
            "El uso digital limita el alcance comercial.",
            "Activa un canal digital de ventas con contenido, seguimiento y métricas.",
            "Aumentar visibilidad y oportunidades de venta recurrente.",
        )

    if data["clients"] < 20:
        add(
            "La base de clientes aún es pequeña.",
            "Lanza una campaña de adquisición con una oferta clara para nuevos clientes.",
            "Validar demanda y reducir dependencia de pocos compradores.",
        )

    if data["survival_months"] < 3:
        add(
            "El capital disponible no cubre suficiente tiempo de operación.",
            "Prepara un fondo de emergencia o una alternativa de financiamiento.",
            "Ganar tiempo para vender, ajustar y crecer sin presión extrema.",
        )

    if data["team"] == "Solo fundador":
        add(
            "El negocio depende demasiado del fundador.",
            "Documenta procesos básicos de ventas, entrega y control financiero.",
            "Facilitar delegación, continuidad y crecimiento ordenado.",
        )

    if data["finance_control"] == "Bajo":
        add(
            "El control financiero es débil.",
            "Crea un tablero semanal de ventas, costos, utilidad y caja.",
            "Tomar mejores decisiones y detectar problemas antes.",
        )

    if not recommendations:
        add(
            "El negocio muestra una base saludable.",
            "Define una meta trimestral de crecimiento con presupuesto e indicadores.",
            "Pasar de estabilidad a expansión medible.",
        )
        add(
            "La operación puede profesionalizarse más.",
            "Estandariza procesos y mide satisfacción de clientes.",
            "Sostener calidad mientras aumentan las ventas.",
        )
        add(
            "Existe oportunidad de escalar canales.",
            "Prueba un canal adicional de adquisición con bajo presupuesto.",
            "Encontrar nuevas fuentes de clientes sin elevar demasiado el riesgo.",
        )

    return recommendations[:3]


def ensure_three_recommendations(recommendations):
    safe_recommendations = list(recommendations[:3])

    for recommendation in GENERAL_RECOMMENDATIONS:
        if len(safe_recommendations) == 3:
            break
        if recommendation not in safe_recommendations:
            safe_recommendations.append(recommendation)

    return safe_recommendations[:3]


def build_30_day_plan(recommendations):
    recommendations = ensure_three_recommendations(recommendations)
    return [
        f"Semana 1: {recommendations[0]['action']}",
        f"Semana 2: {recommendations[1]['action']}",
        f"Semana 3-4: {recommendations[2]['action']}",
    ]


def build_report(data, score, level, recommendations, plan):
    margin_text = "No calculable" if data["sales"] <= 0 else percent(data["margin"] * 100)
    lines = [
        "GEM Venture Planner",
        "Reporte de consolidación emprendedora",
        "",
        f"Emprendimiento: {data['name']}",
        f"Sector: {data['sector']}",
        f"Etapa: {data['stage']}",
        f"Canal principal: {data['channel']}",
        "",
        "Resultado financiero:",
        f"- Ventas mensuales estimadas: {money(data['sales'])}",
        f"- Costos mensuales estimados: {money(data['costs'])}",
        f"- Utilidad mensual: {money(data['utility'])}",
        f"- Margen estimado: {margin_text}",
        f"- Meses de supervivencia: {data['survival_months']:.1f}",
        "",
        "Resultado estratégico:",
        f"- Score de consolidación: {score}/100",
        f"- Estado: {level}",
        "",
        "Plan de acción:",
    ]

    for index, recommendation in enumerate(recommendations, start=1):
        lines.extend(
            [
                "",
                f"Prioridad #{index}",
                f"Problema: {recommendation['problem']}",
                f"Acción recomendada: {recommendation['action']}",
                f"Impacto esperado: {recommendation['impact']}",
            ]
        )

    lines.extend(["", "Plan de 30 días:"])
    lines.extend([f"- {item}" for item in plan])
    lines.extend(
        [
            "",
            "Fuente: www.andresbarriga.com y PDF GEM Ecuador 2025.",
            "Basado en GEM Ecuador 2025.",
            "Creado por Sebastián Zhindon.",
        ]
    )
    return "\n".join(lines)


inject_styles()

with st.container(border=True):
    st.caption("GEM Ecuador 2025")
    st.title("GEM Venture Planner")
    st.subheader("Simulador práctico para emprendedores universitarios ecuatorianos.")
    st.write("Ecuador crea muchos emprendimientos. El reto es lograr que sobrevivan.")
    st.caption("Creado por Sebastián Zhindon")

metric_columns = st.columns(3)
for column, (label, value, help_text) in zip(metric_columns, GEM_INDICATORS):
    with column:
        st.metric(label, value, help=help_text)

st.header("Simulador")
st.caption("Ingresa datos reales o estimados de tu emprendimiento.")

with st.container(border=True):
    top_left, top_right = st.columns(2)
    with top_left:
        name = st.text_input("Nombre del emprendimiento", value="Mi emprendimiento")
        sector = st.selectbox("Sector", SECTORS)
        stage = st.selectbox("Etapa", STAGES, index=2)
    with top_right:
        channel = st.selectbox("Canal principal de venta", CHANNELS)
        formalization = st.selectbox("Formalización", FORMALIZATION)
        team = st.selectbox("Equipo", TEAM_OPTIONS)

    money_col_1, money_col_2, money_col_3, client_col = st.columns(4)
    with money_col_1:
        sales = st.number_input(
            "Ventas mensuales estimadas",
            min_value=0.0,
            value=1200.0,
            step=50.0,
            format="%.2f",
        )
    with money_col_2:
        costs = st.number_input(
            "Costos mensuales estimados",
            min_value=0.0,
            value=850.0,
            step=50.0,
            format="%.2f",
        )
    with money_col_3:
        capital = st.number_input(
            "Capital disponible",
            min_value=0.0,
            value=1500.0,
            step=50.0,
            format="%.2f",
        )
    with client_col:
        clients = st.number_input(
            "Clientes mensuales",
            min_value=0,
            value=25,
            step=1,
        )

    control_col, digital_col = st.columns(2)
    with control_col:
        finance_control = st.radio("Control financiero", LEVELS, index=1, horizontal=True)
    with digital_col:
        digital_use = st.radio("Uso digital", LEVELS, index=1, horizontal=True)

utility = sales - costs
margin = (utility / sales) if sales > 0 else 0
survival_months = calculate_survival_months(capital, costs, utility)

data = {
    "name": name.strip() or "Mi emprendimiento",
    "sector": sector,
    "stage": stage,
    "sales": sales,
    "costs": costs,
    "capital": capital,
    "clients": clients,
    "channel": channel,
    "formalization": formalization,
    "finance_control": finance_control,
    "digital_use": digital_use,
    "team": team,
    "utility": utility,
    "margin": margin,
    "survival_months": survival_months,
}

score, components = calculate_score(data)
level, level_message = get_level(score)
recommendations = ensure_three_recommendations(build_recommendations(data))
plan_30_days = build_30_day_plan(recommendations)
report = build_report(data, score, level, recommendations, plan_30_days)
report_bytes = report.encode("utf-8")
margin_text = "No calculable" if sales <= 0 else percent(margin * 100)
principal_opportunity = get_primary_opportunity(data, components)

st.header("Resultado")

with st.container(border=True):
    st.subheader(data["name"])
    render_executive_summary(
        score,
        level,
        level_message,
        recommendations,
        principal_opportunity,
    )
    render_result_cards(utility, margin_text, survival_months, score, level)
    st.progress(score / 100)
    st.caption(level_message)

st.subheader("Lectura rápida")
render_component_cards(components)

st.header("Plan de acción")

plan_columns = st.columns(3)
for index, recommendation in enumerate(recommendations, start=1):
    with plan_columns[index - 1]:
        with st.container(border=True):
            st.caption(f"Prioridad #{index}")
            st.subheader(recommendation["problem"])
            st.write(recommendation["action"])
            st.caption(recommendation["impact"])

with st.container(border=True):
    st.subheader("Plan de 30 días")
    for action in plan_30_days:
        st.write(f"- {action}")

st.download_button(
    "Descargar reporte TXT",
    data=report_bytes,
    file_name="gem_venture_planner_reporte.txt",
    mime="text/plain; charset=utf-8",
    key="download_report_txt",
)

with st.expander("¿Por qué importa según GEM?"):
    st.write(
        "Ecuador muestra una alta actividad emprendedora temprana, con TEA de 29,63%, "
        "pero solo 6,52% de negocios establecidos. Esta brecha muestra que crear un "
        "emprendimiento no basta: la consolidación exige ventas, margen, capital, "
        "formalización, clientes y gestión."
    )

with st.expander("ROI y UX del producto"):
    st.write(
        "El producto tiene alto ROI porque transforma datos del GEM Ecuador 2025 en una "
        "herramienta accionable para universidades, incubadoras y emprendedores. La UX es "
        "simple: toma pocos minutos, usa datos reales o estimados y entrega un reporte "
        "descargable con prioridades concretas."
    )

st.caption(
    "Fuente: [www.andresbarriga.com](http://www.andresbarriga.com) y PDF GEM Ecuador 2025."
)
st.caption("Basado en GEM Ecuador 2025. Creado por Sebastián Zhindon.")
