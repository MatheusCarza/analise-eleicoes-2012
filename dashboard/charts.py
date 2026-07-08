"""Construtores de gráfico (Altair), seguindo a skill `dataviz` do projeto:
cor categórica (por candidato) em ordem fixa a partir da paleta validada,
cor sequencial (um hue, claro->escuro) para a escala ordinal de concretude,
marcas finas, grid recessivo, tooltip em todo mark e legenda sempre presente
para 2+ séries.
"""

from __future__ import annotations

import altair as alt
import pandas as pd

from dashboard.data import CANDIDATES

# Paleta categórica validada (references/palette.md da skill dataviz), slots 1 e 2
# em ordem fixa: russomanno -> blue, chalita -> aqua. Cores no modo claro.
CANDIDATE_COLOR_SCALE = alt.Scale(
    domain=[CANDIDATES["russomanno"]["name"], CANDIDATES["chalita"]["name"]],
    range=["#2a78d6", "#1baf7a"],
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
    ordenadas pelo total decrescente. `theme_df` tem colunas
    [theme_label, candidate_name, count, total]."""
    order = (
        theme_df.groupby("theme_label")["count"].sum().sort_values(ascending=False).index.tolist()
    )
    chart = (
        alt.Chart(theme_df)
        .mark_bar(cornerRadiusEnd=3)
        .encode(
            y=alt.Y("theme_label:N", sort=order, title=None),
            yOffset=alt.YOffset("candidate_name:N", sort=list(CANDIDATE_COLOR_SCALE.domain)),
            x=alt.X("count:Q", title="Nº de unidades de conteúdo"),
            color=alt.Color("candidate_name:N", scale=CANDIDATE_COLOR_SCALE, title="Candidato"),
            tooltip=[
                alt.Tooltip("theme_label:N", title="Tema"),
                alt.Tooltip("candidate_name:N", title="Candidato"),
                alt.Tooltip("count:Q", title="Unidades"),
            ],
        )
        .properties(height=alt.Step(34))
        .configure(**_BASE_CONFIG)
    )
    return chart


def concreteness_chart(conc_long_df: pd.DataFrame) -> alt.Chart:
    """Barras empilhadas NORMALIZADAS (100%): distribuição proporcional de
    concretude (1/2/3) por candidato. `conc_long_df` tem colunas
    [candidate_name, concreteness, count].

    Normalizado (não contagem bruta) de propósito: Russomanno tem 106 unidades
    e Chalita 24 — um empilhado por contagem absoluta seria dominado pelo volume,
    que o eleitor despriorizou explicitamente (não é o achado desta aba). A
    pergunta desta aba é "qual a composição de cada plano", não "qual é maior"."""
    conc_long_df = conc_long_df.copy()
    conc_long_df["level_label"] = conc_long_df["concreteness"].map(CONCRETENESS_LABELS)
    chart = (
        alt.Chart(conc_long_df)
        .mark_bar(cornerRadiusEnd=3, width=42)
        .encode(
            x=alt.X("candidate_name:N", title=None, sort=list(CANDIDATE_COLOR_SCALE.domain)),
            y=alt.Y("count:Q", stack="normalize", title="Proporção das unidades de conteúdo", axis=alt.Axis(format="%")),
            color=alt.Color(
                "concreteness:O",
                scale=CONCRETENESS_COLOR_SCALE,
                title="Nível de concretude",
                legend=alt.Legend(labelExpr=_concreteness_label_expr()),
            ),
            order=alt.Order("concreteness:O"),
            tooltip=[
                alt.Tooltip("candidate_name:N", title="Candidato"),
                alt.Tooltip("level_label:N", title="Nível"),
                alt.Tooltip("count:Q", title="Unidades (contagem absoluta)"),
            ],
        )
        .properties(height=320)
        .configure(**_BASE_CONFIG)
    )
    return chart


def _concreteness_label_expr() -> str:
    return (
        "datum.value == 1 ? '1 · Abstrato' : "
        "datum.value == 2 ? '2 · Diretriz' : '3 · Ação concreta'"
    )
