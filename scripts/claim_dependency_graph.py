"""Integridad de síntesis sin confundir número estable con orden de prueba.

No adjudica fidelidad ni aprueba revisiones. La autorización de una dependencia
prospectiva sigue requiriendo las puertas de evidencia del corpus. Este módulo
comprueba sintaxis, existencia, autorreferencia, registros retirados y ciclos.
"""
from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Iterable, Mapping

CLAIM_REF = re.compile(r"\bC-\d{3,5}\b")


@dataclass(frozen=True)
class DependencyIssue:
    kind: str
    claim_id: str
    detail: str


def parse_synthesis_refs(value: str) -> list[str] | None:
    """Misma gramática estricta del auditor integral, incluidos rangos."""
    match = re.fullmatch(r"sintesis\(([^()]*)\)", value)
    if not match:
        return None
    refs: list[str] = []
    for part in (part.strip() for part in match.group(1).split(",")):
        found = re.fullmatch(r"C-(\d{3,5})\s*(?:-|–)\s*C-(\d{3,5})", part)
        if found:
            start, end = map(int, found.groups())
            if start > end:
                return None
            refs.extend(f"C-{number:03d}" for number in range(start, end + 1))
        elif CLAIM_REF.fullmatch(part):
            refs.append(part)
        else:
            return None
    return refs if refs and len(refs) == len(set(refs)) else None


def dependency_issues(rows: Iterable[Mapping[str, str]]) -> list[DependencyIssue]:
    """Resultado determinista aunque cambie el orden físico de las filas.

    Un registro de sucesión superado no puede actuar como premisa científica.
    Las glosas que no son registros de sucesión no se reclasifican por este
    mecanismo. No se deducen dependencias desde citas narrativas o Motivo.
    """
    by_id: dict[str, Mapping[str, str]] = {}
    issues: list[DependencyIssue] = []
    for row in rows:
        key = row.get("#", "")
        if not CLAIM_REF.fullmatch(key):
            issues.append(DependencyIssue("identity", key, "Identidad C inválida"))
        elif key in by_id:
            issues.append(DependencyIssue("duplicate", key, "Identidad C duplicada"))
        else:
            by_id[key] = row
    # No se escoge silenciosamente una de dos versiones duplicadas.
    if issues:
        return sorted(set(issues), key=lambda item: (item.claim_id, item.kind, item.detail))
    edges: dict[str, tuple[str, ...]] = {}
    for key in sorted(by_id):
        row = by_id[key]
        attribution = row.get("Atribución", "")
        if attribution in {"expresa", "glosa"}:
            edges[key] = ()
            continue
        refs = parse_synthesis_refs(attribution)
        if refs is None:
            issues.append(DependencyIssue("syntax", key, "Atribución o síntesis inválida"))
            edges[key] = ()
            continue
        valid: list[str] = []
        for ref in refs:
            if ref not in by_id:
                issues.append(DependencyIssue("missing", key, f"Dependencia inexistente: {ref}"))
                continue
            if ref == key:
                issues.append(DependencyIssue("self", key, f"Autorreferencia: {ref}"))
                continue
            premise = by_id[ref]
            if (premise.get("Atribución"), premise.get("Predicado"), premise.get("Vigencia")) == (
                "glosa", "tiene_estado*", "superada",
            ):
                issues.append(DependencyIssue("retired", key, f"Registro retirado usado como premisa: {ref}"))
            valid.append(ref)
        edges[key] = tuple(sorted(valid))

    # DFS iterativo: cadenas largas no dependen del límite de recursión Python.
    finished: set[str] = set()
    for start in sorted(edges):
        if start in finished:
            continue
        path = [start]
        active = {start: 0}
        stack = [iter(edges[start])]
        while stack:
            ref = next(stack[-1], None)
            if ref is None:
                finished.add(path.pop())
                active.pop(next(reversed(active)))
                stack.pop()
            elif ref in active:
                cycle = path[active[ref]:] + [ref]
                issues.append(DependencyIssue("cycle", path[-1], "Ciclo: " + " -> ".join(cycle)))
            elif ref not in finished:
                active[ref] = len(path)
                path.append(ref)
                stack.append(iter(edges[ref]))
    return sorted(set(issues), key=lambda item: (item.claim_id, item.kind, item.detail))
