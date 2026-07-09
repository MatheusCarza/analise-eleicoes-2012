"""Construtores de gráfico (Altair), seguindo a skill `dataviz` do projeto:
cor categórica (por candidato) em ordem fixa a partir da paleta validada,
cor sequencial (um hue, claro->escuro) para a escala ordinal de concretude,
marcas finas, grid recessivo, tooltip em todo mark e legenda sempre presente
para 2+ séries.
"""

from __future__ import annotations

import altair as alt
import pandas as pd

from dashboard.data import CANDIDATES, THEMES

CHALITA_NAME = CANDIDATES["chalita"]["name"]
GOVERNANCA_LABEL = THEMES["governanca_geral"]

# Paleta categórica validada (references/palette.md da skill dataviz), slots 1 e 6
# em ordem fixa: russomanno -> blue, chalita -> red. Escolhido deliberadamente como
# o par de maior contraste perceptual dentro da paleta (polos opostos usados até
# para codificar polaridade), a pedido do usuário — a atribuição por candidato
# permanece fixa em todo o app. Cores no modo claro.
CANDIDATE_COLOR_SCALE = alt.Scale(
    domain=[CANDIDATES["russomanno"]["name"], CANDIDATES["chalita"]["name"]],
    range=["#2a78d6", "#e34948"],
)

# Rampa sequencial (um único hue "blue", claro->escuro) para a escala ORDINAL de
# concretude (1 = abstrato ... 3 = ação concreta) — não é identidade, é magnitude,
# por isso não usa a paleta categórica. Piso ordinal da skill dataviz: no modo
# claro o degrau mais próximo da superfície não pode ser mais claro que o step 250
# (#86b6ef, 2.06:1) — por isso o nível 1 usa esse step, não o 150.
CONCRETENESS_COLOR_SCALE = alt.Scale(
    domain=[1, 2, 3],
    range=["#86b6ef", "#5598e7", "#1c5cab"],
)

CONCRETENESS_LABELS = {
    1: "1 · Slogan / princípio abstrato",
    2: "2 · Diretriz / objetivo geral",
    3: "3 · Ação concreta e fiscalizável",
}

MUTED_INK = "#898781"
GRIDLINE = "#e1e0d9"

_BASE_CONFIG = {
    "view": {"stroke": None},
    "axis": {
        "domainColor": "#c3c2b7",
        "gridColor": GRIDLINE,
        "labelColor": MUTED_INK,
        "titleColor": MUTED_INK,
        "tickColor": "#c3c2b7",
    },
    "legend": {"labelColor": "#0b0b0b", "titleColor": "#0b0b0b"},
}


def theme_emphasis_chart(theme_df: pd.DataFrame) -> alt.Chart:
    """Barras agrupadas horizontais: nº de unidades por tema, por candidato,
    ordenadas pelo total decrescente, com rótulo direto do valor ao final de
    cada barra não-zero. `theme_df` tem colunas
    [theme_label, candidate_name, count, total]."""
    order = (
        theme_df.groupby("theme_label")["count"].sum().sort_values(ascending=False).index.tolist()
    )
    base = alt.Chart(theme_df).encode(
        y=alt.Y("theme_label:N", sort=order, title=None),
        yOffset=alt.YOffset("candidate_name:N", sort=list(CANDIDATE_COLOR_SCALE.domain)),
        x=alt.X("count:Q", title="Nº de unidades de conteúdo"),
        tooltip=[
            alt.Tooltip("theme_label:N", title="Tema"),
            alt.Tooltip("candidate_name:N", title="Candidato"),
            alt.Tooltip("count:Q", title="Unidades"),
        ],
    )
    bars = base.mark_bar(cornerRadiusEnd=3).encode(
        color=alt.Color("candidate_name:N", scale=CANDIDATE_COLOR_SCALE, title="Candidato"),
    )
    labels = (
        base.transform_filter(alt.datum.count > 0)
        .mark_text(align="left", dx=4, baseline="middle", fontSize=11, color="#52514e")
        .encode(text=alt.Text("count:Q"))
    )
    # Anotação fixa: a maior barra do gráfico é "Governança e Princípios Gerais" de
    # Chalita, e sem contexto pareceria só "o tema mais falado" — o texto deixa claro
    # que é conteúdo conceitual, não um setor comparável aos das demais barras.
    annotation = (
        base.transform_filter(
            (alt.datum.theme_label == GOVERNANCA_LABEL) & (alt.datum.candidate_name == CHALITA_NAME)
        )
        .mark_text(align="left", dx=28, baseline="middle", fontSize=10, fontStyle="italic", color=MUTED_INK)
        .encode(text=alt.value("⚠ conteúdo conceitual — não comparável setor a setor"))
    )
    chart = (
        (bars + labels + annotation)
        .properties(
            height=alt.Step(34),
            title=alt.TitleParams(
                text="Unidades de conteúdo por tema",
                subtitle="Barras maiores = mais atenção do candidato àquele tema",
                anchor="start",
            ),
        )
        .configure(**_BASE_CONFIG)
    )
    return chart


def concreteness_chart(conc_long_df: pd.DataFrame) -> alt.Chart:
    """Barras empilhadas NORMALIZADAS (100%): distribuição proporcional de
    concretude (1/2/3) por candidato, com rótulo de percentual em cada segmento.
    `conc_long_df` tem colunas [candidate_name, concreteness, count].

    Normalizado (não contagem bruta) de propósito: Russomanno tem 106 unidades
    e Chalita 24 — um empilhado por contagem absoluta seria dominado pelo volume,
    que o eleitor despriorizou explicitamente (não é o achado desta aba). A
    pergunta desta aba é "qual a composição de cada plano", não "qual é maior"."""
    conc_long_df = conc_long_df.copy()
    conc_long_df["level_label"] = conc_long_df["concreteness"].map(CONCRETENESS_LABELS)

    # Vega-Lite não centraliza texto automaticamente dentro de segmentos empilhados
    # (o mark_text herda apenas a borda superior acumulada da pilha, não o meio) —
    # por isso a posição do rótulo é calculada manualmente aqui: soma acumulada da
    # proporção até o nível atual, menos metade da própria fatia.
    base_calc = (
        alt.Chart(conc_long_df)
        .transform_joinaggregate(total="sum(count)", groupby=["candidate_name"])
        .transform_calculate(percent="datum.count / datum.total")
        .transform_window(
            cume_percent="sum(percent)",
            groupby=["candidate_name"],
            sort=[{"field": "concreteness"}],
            frame=[None, 0],
        )
        .transform_calculate(mid_percent="datum.cume_percent - datum.percent / 2")
        .encode(
            x=alt.X(
                "candidate_name:N",
                title=None,
                sort=list(CANDIDATE_COLOR_SCALE.domain),
                scale=alt.Scale(paddingInner=0.6, paddingOuter=0.4),
            ),
            tooltip=[
                alt.Tooltip("candidate_name:N", title="Candidato"),
                alt.Tooltip("level_label:N", title="Nível"),
                alt.Tooltip("count:Q", title="Unidades (contagem absoluta)"),
            ],
        )
    )

    bars = base_calc.mark_bar(cornerRadiusEnd=3).encode(
        y=alt.Y(
            "count:Q",
            stack="normalize",
            title="Proporção das unidades de conteúdo",
            axis=alt.Axis(format="%"),
        ),
        order=alt.Order("concreteness:O"),
        color=alt.Color(
            "concreteness:O",
            scale=CONCRETENESS_COLOR_SCALE,
            title="Nível de concretude",
            legend=alt.Legend(labelExpr=_concreteness_label_expr()),
        ),
    )
    labels = base_calc.mark_text(baseline="middle", fontSize=11).encode(
        y=alt.Y("mid_percent:Q", title=None, scale=alt.Scale(domain=[0, 1])),
        text=alt.Text("percent:Q", format=".0%"),
        color=alt.condition(alt.datum.concreteness == 1, alt.value("#0b0b0b"), alt.value("#ffffff")),
    )
    # Anotação fixa: Chalita não tem nenhuma unidade de nível 3 (ação concreta) — a
    # ausência de uma cor no gráfico não fala por si só, por isso é nomeada aqui,
    # ancorada no topo da pilha de Chalita (soma acumulada = 1.0 no último segmento).
    annotation = (
        base_calc.transform_filter(
            (alt.datum.candidate_name == CHALITA_NAME) & (alt.datum.concreteness == 2)
        )
        .mark_text(align="center", dy=-10, baseline="bottom", fontSize=10, fontStyle="italic", color=MUTED_INK)
        .encode(
            y=alt.Y("cume_percent:Q", title=None, scale=alt.Scale(domain=[0, 1])),
            text=alt.value("0% nível 3"),
        )
    )
    chart = (
        (bars + labels + annotation)
        .resolve_scale(y="shared")
        .properties(
            width=220,
            height=320,
            title=alt.TitleParams(
                text="Composição de cada plano por nível de concretude",
                subtitle="Proporção, não contagem absoluta — Russomanno tem 106 unidades e Chalita 24",
                anchor="start",
            ),
        )
        .configure(**_BASE_CONFIG)
    )
    return chart


def _concreteness_label_expr() -> str:
    return (
        "datum.value == 1 ? '1 · Abstrato' : "
        "datum.value == 2 ? '2 · Diretriz' : '3 · Ação concreta'"
    )
