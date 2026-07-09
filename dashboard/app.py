"""Dashboard comparativo dos planos de governo de Celso Russomanno e Gabriel
Chalita para a Prefeitura de São Paulo (eleições municipais de 2012).

Roda: streamlit run dashboard/app.py
"""

from __future__ import annotations

import sys
from pathlib import Path

# Garante que a raiz do projeto esteja no sys.path, independentemente do cwd de
# onde `streamlit run` foi chamado — sem isso, `import dashboard.*` só funciona
# por acidente quando o comando é executado a partir da raiz do projeto.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd
import streamlit as st

from dashboard.charts import concreteness_chart, theme_emphasis_chart
from dashboard.data import ALL_UNITS, BRANDED_TERMS, CANDIDATES, CHALITA_UNITS, RUSSOMANNO_UNITS, THEME_DESCRIPTIONS, THEMES
from dashboard.mapreduce import (
    map_concreteness,
    map_tags,
    map_units,
    run_concreteness_pipeline,
    run_overlap_pipeline,
    run_theme_pipeline,
    shuffle,
)

st.set_page_config(page_title="Russomanno vs. Chalita — Planos de Governo 2012", layout="wide")

CAND_NAME = {k: v["name"] for k, v in CANDIDATES.items()}


@st.cache_data
def get_theme_aggregates():
    return run_theme_pipeline(ALL_UNITS)


@st.cache_data
def get_concreteness_aggregates():
    return run_concreteness_pipeline(ALL_UNITS)


@st.cache_data
def get_overlap_aggregates():
    return run_overlap_pipeline(ALL_UNITS)


theme_aggregates = get_theme_aggregates()
concreteness_aggregates = get_concreteness_aggregates()
overlap_aggregates = get_overlap_aggregates()

# Lacunas por tema setorial (exclui o catch-all "governanca_geral", que não é um
# setor comparável) — calculado uma vez aqui e reaproveitado pelo resumo executivo
# e pela aba "Lacunas e Convergências".
gap_rows = []
for agg in theme_aggregates:
    if agg.theme_key == "governanca_geral":
        continue
    r = agg.counts_by_candidate.get("russomanno", 0)
    c = agg.counts_by_candidate.get("chalita", 0)
    gap_rows.append(
        {
            "Tema": agg.theme_label,
            CAND_NAME["russomanno"]: r,
            CAND_NAME["chalita"]: c,
            "Assimetria": abs(r - c),
        }
    )
gap_df = pd.DataFrame(gap_rows).sort_values("Assimetria", ascending=False)
missing_chalita = gap_df[gap_df[CAND_NAME["chalita"]] == 0]["Tema"].tolist()
missing_russomanno = gap_df[gap_df[CAND_NAME["russomanno"]] == 0]["Tema"].tolist()

mean_by_cand = {a.candidate: a.mean for a in concreteness_aggregates}
top_theme = {
    cand_key: max(
        ((a.theme_label, a.counts_by_candidate.get(cand_key, 0)) for a in theme_aggregates),
        key=lambda pair: pair[1],
    )
    for cand_key in CANDIDATES
}

st.title("Russomanno vs. Chalita — Planos de Governo (Prefeitura de São Paulo, 2012)")
st.caption(
    "Comparação construída com um pipeline MapReduce (map → shuffle → reduce) sobre o "
    "conteúdo extraído dos dois planos de governo oficiais. Veja a aba **Metodologia** "
    "para os detalhes do processamento."
)

st.markdown("#### Resumo executivo")
kpi1, kpi2, kpi3, kpi4 = st.columns(4)
kpi1.metric(f"Concretude média — {CAND_NAME['russomanno']}", f"{mean_by_cand['russomanno']:.2f} / 3")
kpi2.metric(f"Concretude média — {CAND_NAME['chalita']}", f"{mean_by_cand['chalita']:.2f} / 3")
kpi3.metric("Setores sem proposta de Chalita", f"{len(missing_chalita)} de {len(gap_df)}")
kpi4.metric("Convergências reais entre os planos", len(overlap_aggregates))

st.markdown(
    f"- **Ênfase** — {CAND_NAME['russomanno']} fala mais de **{top_theme['russomanno'][0]}** "
    f"({top_theme['russomanno'][1]} unidades); {CAND_NAME['chalita']} concentra-se em "
    f"**{top_theme['chalita'][0]}** ({top_theme['chalita'][1]} unidades) — um tema de princípios "
    "gerais, não um setor de política pública.\n"
    f"- **Concretude** — o plano de {CAND_NAME['russomanno']} tem média "
    f"{mean_by_cand['russomanno']:.2f}/3 (a maioria são ações nomeadas e fiscalizáveis); o de "
    f"{CAND_NAME['chalita']} tem média {mean_by_cand['chalita']:.2f}/3 (predominam princípios e "
    "diretrizes gerais, sem meta específica). Veja como essa média é calculada na aba "
    "**Concretude vs. Abstração**.\n"
    f"- **Lacunas** — {CAND_NAME['chalita']} não apresenta propostas específicas em "
    f"{len(missing_chalita)} dos {len(gap_df)} setores comparáveis; os dois planos só convergem de "
    f"fato em {len(overlap_aggregates)} pontos (ver aba **Lacunas e Convergências**)."
)
st.divider()

tab_emphasis, tab_concreteness, tab_gaps, tab_detail, tab_other, tab_method = st.tabs(
    [
        "Ênfase Temática",
        "Concretude vs. Abstração",
        "Lacunas e Convergências",
        "Por Tema (detalhe)",
        "Outras Observações",
        "Metodologia",
    ]
)

# ---------------------------------------------------------------------------
# Aba 1 — Ênfase Temática
# ---------------------------------------------------------------------------
with tab_emphasis:
    st.subheader("Em que tema cada candidato concentra mais atenção?")
    st.markdown(
        "Cada barra conta quantas propostas/princípios o candidato dedica a um tema. "
        "Se você se importa mais com um assunto específico (educação, segurança...), "
        "é aqui que se vê **quem fala mais sobre ele** — não é uma nota de qualidade, "
        "só de volume de atenção."
    )

    rows = []
    for agg in theme_aggregates:
        for cand_key, count in agg.counts_by_candidate.items():
            rows.append({"theme_label": agg.theme_label, "candidate_name": CAND_NAME[cand_key], "count": count})
    theme_df = pd.DataFrame(rows)

    st.altair_chart(theme_emphasis_chart(theme_df), use_container_width=True)

    totals_by_cand = {
        cand_key: sum(agg.counts_by_candidate.get(cand_key, 0) for agg in theme_aggregates)
        for cand_key in CANDIDATES
    }
    for cand_key in CANDIDATES:
        top3 = (
            theme_df[theme_df["candidate_name"] == CAND_NAME[cand_key]]
            .sort_values("count", ascending=False)
            .head(3)["theme_label"]
            .tolist()
        )
        st.markdown(f"**Top 3 temas de {CAND_NAME[cand_key]}:** {', '.join(top3)}")

    st.caption(
        f"Contexto (não é o achado principal, apenas volume total): "
        f"{CAND_NAME['russomanno']} = {totals_by_cand['russomanno']} unidades de conteúdo · "
        f"{CAND_NAME['chalita']} = {totals_by_cand['chalita']} unidades de conteúdo. "
        f"O plano de Chalita é majoritariamente de princípios/diretrizes (ver aba Concretude)."
    )

    with st.expander("O que cada tema inclui"):
        for theme_key, theme_label in THEMES.items():
            st.markdown(f"**{theme_label}** — {THEME_DESCRIPTIONS[theme_key]}")

# ---------------------------------------------------------------------------
# Aba 2 — Concretude vs. Abstração
# ---------------------------------------------------------------------------
with tab_concreteness:
    st.subheader("O quanto cada proposta é uma ação concreta e fiscalizável, ou um princípio genérico?")
    st.markdown(
        "Cada item dos dois planos foi classificado em um de três níveis, lendo o texto original:\n"
        "- **Nível 1 — Slogan/princípio**: uma frase de valor, sem ação associada (ex.: \"Governo da Verdade\").\n"
        "- **Nível 2 — Diretriz/objetivo geral**: aponta uma direção, mas sem meta específica "
        "(ex.: \"racionalizar os gastos públicos\").\n"
        "- **Nível 3 — Ação concreta e fiscalizável**: nomeia um programa, uma meta numérica ou um "
        "verbo de ação específico (ex.: \"instituir a tarifa proporcional de ônibus\").\n\n"
        "Quanto mais um plano se concentra no nível 3, mais fácil é cobrar o candidato depois; "
        "quanto mais concentrado em 1-2, mais a promessa fica em aberto para ser interpretada."
    )

    conc_rows = []
    for agg in concreteness_aggregates:
        for level, count in agg.distribution.items():
            conc_rows.append({"candidate_name": CAND_NAME[agg.candidate], "concreteness": level, "count": count})
    conc_df = pd.DataFrame(conc_rows)

    st.altair_chart(concreteness_chart(conc_df), use_container_width=True)

    agg_by_cand = {a.candidate: a for a in concreteness_aggregates}

    def _formula(agg):
        dist = agg.distribution
        terms = " + ".join(f"{dist.get(lvl, 0)}×{lvl}" for lvl in (1, 2, 3))
        total = sum(dist.values())
        return f"({terms}) ÷ {total} = {agg.mean:.2f}"

    with st.expander("Como essa média é calculada?"):
        st.markdown(
            "A média é a soma de (nº de unidades naquele nível × o nível) dividida pelo total de "
            "unidades do candidato:\n\n"
            f"- {CAND_NAME['russomanno']}: {_formula(agg_by_cand['russomanno'])}\n"
            f"- {CAND_NAME['chalita']}: {_formula(agg_by_cand['chalita'])}\n\n"
            "**Importante**: nível de concretude é uma escala *ordinal* — 1/2/3 são categorias "
            "de concretude, não unidades numéricas igualmente espaçadas. Tratá-las como número "
            "para calcular uma média é uma simplificação deliberada que permite comparar os dois "
            "planos num único índice; leia o resultado como um **índice comparativo**, não como "
            "uma medida absoluta de qualidade."
        )

    col1, col2 = st.columns(2)
    with col1:
        st.metric(f"Concretude média — {CAND_NAME['russomanno']}", f"{agg_by_cand['russomanno'].mean:.2f} / 3")
        st.markdown("**Exemplo nível 3 (ação concreta):**")
        st.markdown("> \"Instituir a tarifa proporcional, estabelecendo valor mínimo e máximo ao usuário...\"")
        st.markdown("**Exemplo nível 2 (mais genérico):**")
        st.markdown("> \"Aplicar critérios ambientais e de sustentabilidade para todas as ações feitas pela prefeitura.\"")
    with col2:
        st.metric(f"Concretude média — {CAND_NAME['chalita']}", f"{agg_by_cand['chalita'].mean:.2f} / 3")
        st.markdown("**Exemplo nível 3 (ação concreta):**")
        st.markdown("> \"Reavaliar e atualizar o Plano Diretor de São Paulo.\"")
        st.markdown("**Exemplo nível 1 (slogan/princípio):**")
        st.markdown("> \"Governo da Verdade — porque só a transparência vai garantir uma atuação eficiente.\"")

    chalita_n3 = agg_by_cand["chalita"].distribution.get(3, 0)
    chalita_total = agg_by_cand["chalita"].total
    st.info(
        f"O plano de Chalita tem {chalita_n3} de {chalita_total} unidades em nível 3 "
        f"({chalita_n3 / chalita_total:.0%}) — poucas, mas não zero: são diretrizes que nomeiam um "
        "instrumento legal ou institucional específico e existente (ex.: o Plano Diretor, as "
        "subprefeituras, a Emenda n.30 da Lei Orgânica) sobre o qual incide uma ação verificável. "
        "A maioria do plano, ainda assim, permanece em princípios e diretrizes gerais (níveis 1-2) "
        "sem meta ou programa nomeado por setor."
    )

# ---------------------------------------------------------------------------
# Aba 3 — Lacunas e Convergências
# ---------------------------------------------------------------------------
with tab_gaps:
    st.subheader("Temas onde um candidato praticamente não fala nada")
    st.markdown(
        "Um tema com contagem zero não é só uma curiosidade estatística — é um **sinal de alerta**: "
        "o candidato pode não ter uma posição formada sobre aquele assunto, ou pode ter deixado de "
        "priorizá-lo no documento. A tabela abaixo ordena os temas pela maior diferença entre os dois "
        "candidatos (coluna \"Assimetria\")."
    )

    st.dataframe(gap_df, width="stretch", hide_index=True)

    if missing_chalita:
        st.warning(f"**{CAND_NAME['chalita']} não apresenta propostas específicas para:** {', '.join(missing_chalita)}")
    if missing_russomanno:
        st.warning(f"**{CAND_NAME['russomanno']} não apresenta propostas específicas para:** {', '.join(missing_russomanno)}")
    st.caption(
        "Exclui o tema catch-all \"Governança e Princípios Gerais\", onde a maior parte do "
        "conteúdo conceitual de Chalita está concentrada — ver aba Concretude."
    )

    st.markdown("---")
    st.subheader("Convergências — pontos onde os dois planos genuinamente se tocam")
    st.markdown(
        "Apesar da assimetria acima, existem **4 pontos concretos** onde os dois candidatos "
        "tratam do mesmo assunto — vale a pena ler lado a lado, porque mostra a diferença de "
        "estilo (concreto vs. abstrato) aplicada a um mesmo tema."
    )
    if not overlap_aggregates:
        st.write("Nenhuma convergência detectada.")
    for ov in overlap_aggregates:
        st.markdown(f"**{ov.tag.capitalize()}**")
        cols = st.columns(2)
        units_by_cand = {u.candidate: u for u in ov.units}
        for col, cand_key in zip(cols, CANDIDATES.keys()):
            with col:
                unit = units_by_cand.get(cand_key)
                st.markdown(f"_{CAND_NAME[cand_key]}_")
                st.markdown(f"> {unit.text}" if unit else "_(sem menção a este ponto)_")

# ---------------------------------------------------------------------------
# Aba 4 — Por Tema (detalhe)
# ---------------------------------------------------------------------------
with tab_detail:
    st.subheader("Comparação lado a lado, por tema")
    theme_key = st.selectbox(
        "Escolha um tema", options=list(THEMES.keys()), format_func=lambda k: THEMES[k]
    )
    st.caption(THEME_DESCRIPTIONS[theme_key])
    agg = next(a for a in theme_aggregates if a.theme_key == theme_key)

    col1, col2 = st.columns(2)
    for col, cand_key in zip((col1, col2), CANDIDATES.keys()):
        with col:
            st.markdown(f"#### {CAND_NAME[cand_key]}")
            units = agg.units_by_candidate.get(cand_key, [])
            if not units:
                st.write("_Sem propostas específicas registradas neste tema no documento._")
            for u in units:
                st.markdown(f"- ({u.content_type} · nível {u.concreteness}) {u.text}")

# ---------------------------------------------------------------------------
# Aba 5 — Outras Observações (secundário)
# ---------------------------------------------------------------------------
with tab_other:
    st.caption("Leituras qualitativas/exploratórias — não são conclusões quantitativas do pipeline MapReduce.")
    with st.expander("Leituras de vocabulário político"):
        st.markdown(
            "- **Russomanno**: vocabulário de eficiência/tecnologia/gestão — recorrência do "
            "conceito \"Programa Administração Inteligente\" como eixo unificador de quase "
            "todas as áreas.\n"
            "- **Chalita**: vocabulário de desigualdade socioespacial, descentralização e "
            "participação democrática — enquadramento mais sociológico/territorial do que operacional."
        )
    with st.expander("Marcas registradas (nomes de programas e slogans)"):
        for cand_key, terms in BRANDED_TERMS.items():
            st.markdown(f"**{CAND_NAME[cand_key]}:** " + " · ".join(terms))

# ---------------------------------------------------------------------------
# Aba 6 — Metodologia
# ---------------------------------------------------------------------------
with tab_method:
    st.subheader("Como os dados foram processados (MapReduce)")
    st.markdown(
        "Os dois planos de governo foram lidos na íntegra e cada proposta/princípio virou um "
        "\"cartão\" com um tema, um tipo e um nível de concretude anotados. Esses cartões passam "
        "por três processos, cada um respondendo a uma das perguntas das abas anteriores:\n\n"
        "1. **Map** — cada cartão recebe uma etiqueta (o tema, no Job 1; o candidato, no Job 2; "
        "ou uma tag de convergência, no Job 3).\n"
        "2. **Shuffle** — os cartões são empilhados de acordo com a etiqueta: todos os cartões de "
        "\"Educação\" numa pilha, todos os de \"Segurança\" em outra, e assim por diante.\n"
        "3. **Reduce** — cada pilha é resumida a um número: quantos cartões de cada candidato ela "
        "tem (Job 1), qual a média de concretude (Job 2), ou se mais de um candidato aparece nela — "
        "uma convergência real (Job 3).\n\n"
        "Isso é o que alimenta, respectivamente, as abas **Ênfase Temática/Lacunas**, "
        "**Concretude vs. Abstração** e as **Convergências** (dentro de Lacunas e Convergências)."
    )

    st.warning(
        "**Limitação metodológica:** o tema, o tipo e o nível de concretude de cada unidade, "
        "assim como as 4 tags de convergência (funcionalismo, informatização, subprefeituras, "
        "centro), foram atribuídos por **leitura humana** dos dois PDFs — não por um classificador "
        "automático de texto. Outro leitor poderia rotular um item de forma um pouco diferente. "
        "A média de concretude, em especial, trata uma escala ordinal (1/2/3) como se fosse "
        "numérica para permitir comparação — veja o cálculo detalhado na aba **Concretude vs. "
        "Abstração**."
    )

    with st.expander("Reauditoria da nota de concretude — o que mudou e por quê"):
        st.markdown(
            "Uma revisão comparou itens de estrutura equivalente nos dois candidatos e encontrou "
            "uma inconsistência real: o formato do documento do Russomanno (lista numerada, verbos "
            "de ação curtos) estava puxando notas de concretude para cima mesmo quando o conteúdo "
            "não era mais específico que uma diretriz do Chalita. Exemplo mais direto — dois itens "
            "quase idênticos, notas diferentes antes da correção:\n\n"
            "- Russomanno: *\"Informatizar todo o sistema de educação municipal\"* — nível 3\n"
            "- Chalita: *\"Modernizar, informatizar e interligar a gestão pública municipal...\"* — nível 2\n\n"
            "A régua foi reescrita com critérios explícitos (ver docstring de `dashboard/data.py`) e "
            "reaplicada aos 130 itens dos dois candidatos, não só aos do Chalita. Resultado: **11 "
            "itens do Russomanno foram rebaixados** (3→2) e **5 itens do Chalita foram promovidos** "
            "(2→3, todos citando um instrumento legal ou institucional específico e existente — "
            "Plano Diretor, subprefeituras, orçamento municipal, Emenda n.30 da Lei Orgânica). A "
            "média de Russomanno caiu de 2.76 para 2.66; a de Chalita subiu de 1.75 para 1.96. A "
            "diferença entre os dois diminuiu, mas não desapareceu — o que sobra depois da correção "
            "é uma diferença real entre os documentos, não um artefato da forma como foram lidos."
        )

    with st.expander("Detalhes técnicos — contagem ao vivo de cada job"):
        for title, map_fn, label in [
            ("Job 1 — Ênfase temática / Áreas esquecidas", map_units, "tema"),
            ("Job 2 — Concretude vs. abstração", map_concreteness, "candidato"),
            ("Job 3 — Convergências", map_tags, "tag"),
        ]:
            pairs = map_fn(ALL_UNITS)
            grouped = shuffle(pairs)
            st.markdown(
                f"**{title}** — map emitiu **{len(pairs)}** pares `({label}, unidade)` → "
                f"shuffle agrupou em **{len(grouped)}** chaves distintas de `{label}` → "
                f"reduce produziu **{len(grouped)}** linhas agregadas."
            )

    st.markdown("---")
    st.markdown(
        "**Nota sobre os documentos-fonte:** o plano de Russomanno (PRB) é um documento "
        "operacional de 6 páginas com 10 áreas numeradas e 106 propostas itemizadas (nem todas "
        "igualmente concretas — ver aba Concretude vs. Abstração). "
        "O plano de Chalita (PMDB) é um documento de 12 páginas majoritariamente conceitual — "
        "6 princípios, 4 objetivos e 14 diretrizes de governança — sem itemização setorial "
        "equivalente. Essa assimetria é tratada como um achado central da análise, não como "
        "uma limitação a ser escondida."
    )
    st.caption("Fonte: planos de governo oficiais registrados para as eleições municipais de São Paulo, 2012.")
