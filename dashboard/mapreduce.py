"""Pipeline MapReduce (map -> shuffle/group-by-key -> reduce) sobre os ContentUnit
estáticos de dashboard/data.py. Três jobs independentes, cada um alimentando uma
das três análises prioritárias definidas para o dashboard: ênfase temática,
concretude vs. abstração e áreas esquecidas/convergências.
"""

from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass

from dashboard.data import ContentUnit, THEMES

Pair = tuple[str, ContentUnit]


def shuffle(pairs: list[Pair]) -> dict[str, list[ContentUnit]]:
    """SHUFFLE/GROUP-BY-KEY: agrupa os valores emitidos pelo map, por chave."""
    grouped: dict[str, list[ContentUnit]] = defaultdict(list)
    for key, value in pairs:
        grouped[key].append(value)
    return grouped


# ---------------------------------------------------------------------------
# Job 1 — ênfase temática / áreas esquecidas
# ---------------------------------------------------------------------------

@dataclass
class ThemeAggregate:
    theme_key: str
    theme_label: str
    counts_by_candidate: dict[str, int]
    counts_by_content_type: dict[str, dict[str, int]]
    units_by_candidate: dict[str, list[ContentUnit]]
    exclusive_to: str | None


def map_units(units: list[ContentUnit]) -> list[Pair]:
    """MAP: emite (theme_key, unit) para cada unidade de conteúdo."""
    return [(u.theme, u) for u in units]


def reduce_theme(theme_key: str, units: list[ContentUnit]) -> ThemeAggregate:
    """REDUCE: chamada uma vez por chave (tema) com todos os valores agrupados."""
    counts: dict[str, int] = defaultdict(int)
    by_type: dict[str, dict[str, int]] = defaultdict(lambda: defaultdict(int))
    by_cand: dict[str, list[ContentUnit]] = defaultdict(list)
    for u in units:
        counts[u.candidate] += 1
        by_type[u.candidate][u.content_type] += 1
        by_cand[u.candidate].append(u)
    present = {c for c, n in counts.items() if n > 0}
    return ThemeAggregate(
        theme_key=theme_key,
        theme_label=THEMES[theme_key],
        counts_by_candidate=dict(counts),
        counts_by_content_type={c: dict(t) for c, t in by_type.items()},
        units_by_candidate=dict(by_cand),
        exclusive_to=(present.pop() if len(present) == 1 else None),
    )


def run_theme_pipeline(units: list[ContentUnit]) -> list[ThemeAggregate]:
    grouped = shuffle(map_units(units))
    return [reduce_theme(key, values) for key, values in grouped.items()]


# ---------------------------------------------------------------------------
# Job 2 — concretude vs. abstração
# ---------------------------------------------------------------------------

@dataclass
class ConcretenessAggregate:
    candidate: str
    mean: float
    distribution: dict[int, int]  # nível (1/2/3) -> contagem
    total: int


def map_concreteness(units: list[ContentUnit]) -> list[Pair]:
    """MAP: emite (candidate, unit) para cada unidade — a chave de agrupamento
    deste job é o candidato, não o tema."""
    return [(u.candidate, u) for u in units]


def reduce_concreteness(candidate: str, units: list[ContentUnit]) -> ConcretenessAggregate:
    """REDUCE: agrega a distribuição de concretude por candidato."""
    distribution: dict[int, int] = defaultdict(int)
    for u in units:
        distribution[u.concreteness] += 1
    total = len(units)
    mean = sum(u.concreteness for u in units) / total if total else 0.0
    return ConcretenessAggregate(
        candidate=candidate,
        mean=round(mean, 2),
        distribution=dict(distribution),
        total=total,
    )


def run_concreteness_pipeline(units: list[ContentUnit]) -> list[ConcretenessAggregate]:
    grouped = shuffle(map_concreteness(units))
    return [reduce_concreteness(key, values) for key, values in grouped.items()]


# ---------------------------------------------------------------------------
# Job 3 — convergências entre candidatos via tags
# ---------------------------------------------------------------------------

@dataclass
class OverlapAggregate:
    tag: str
    candidates: list[str]
    units: list[ContentUnit]


def map_tags(units: list[ContentUnit]) -> list[Pair]:
    """MAP: emite (tag, unit) para cada tag de cada unidade."""
    return [(tag, u) for u in units for tag in u.tags]


def reduce_tag(tag: str, units: list[ContentUnit]) -> OverlapAggregate:
    """REDUCE: agrega por tag; só é overlap real se mais de um candidato aparece."""
    candidates = sorted({u.candidate for u in units})
    return OverlapAggregate(tag=tag, candidates=candidates, units=units)


def run_overlap_pipeline(units: list[ContentUnit]) -> list[OverlapAggregate]:
    grouped = shuffle(map_tags(units))
    aggregates = [reduce_tag(key, values) for key, values in grouped.items()]
    return [a for a in aggregates if len(a.candidates) > 1]
