"""Ficciones de integridad, no revisiones de afirmaciones científicas."""
import itertools
import unittest

from scripts.claim_dependency_graph import dependency_issues, parse_synthesis_refs


def row(key, attribution="expresa", **kwargs):
    return {"#": key, "Atribución": attribution, "Predicado": "posee_rasgo", "Vigencia": "vigente", **kwargs}


class ClaimDependencyGraphTests(unittest.TestCase):
    def test_forward_and_backward_dag_have_identical_semantics(self):
        for rows in (
            [row("C-001"), row("C-002", "sintesis(C-001)")],
            [row("C-001", "sintesis(C-002)"), row("C-002")],
        ):
            self.assertEqual(dependency_issues(rows), [])

    def test_missing_self_and_retired_premises_are_not_allowed(self):
        self.assertEqual(dependency_issues([row("C-001", "sintesis(C-002)")])[0].kind, "missing")
        self.assertEqual(dependency_issues([row("C-001", "sintesis(C-001)")])[0].kind, "self")
        records = [row("C-001", "sintesis(C-002)"), row("C-002", "glosa", Predicado="tiene_estado*", Vigencia="superada")]
        self.assertEqual(dependency_issues(records)[0].kind, "retired")

    def test_duplicate_id_cannot_select_a_convenient_version(self):
        records = [row("C-001"), row("C-001", "sintesis(C-999)")]
        self.assertEqual(dependency_issues(records)[0].kind, "duplicate")
        self.assertEqual(dependency_issues(records), dependency_issues(reversed(records)))

    def test_unknown_attribution_invalid_id_and_malformed_refs_fail(self):
        self.assertEqual(dependency_issues([row("not-a-claim")])[0].kind, "identity")
        for attribution in (
            "sintesis", "sintesis()", "sintesis(C-001,,C-002)",
            "sintesis(C-001; C-002)", "sintesis(C-002–C-001)",
            "sintesis(C-001, C-001)", "sintesis(C-001) extra", "no evaluado",
        ):
            with self.subTest(attribution=attribution):
                self.assertEqual(dependency_issues([row("C-003", attribution)])[0].kind, "syntax")

    def test_range_expands_interiors_and_rejects_overlap(self):
        self.assertEqual(parse_synthesis_refs("sintesis(C-001–C-003,C-005)"), ["C-001", "C-002", "C-003", "C-005"])
        self.assertIsNone(parse_synthesis_refs("sintesis(C-001–C-003,C-002)"))
        self.assertEqual(parse_synthesis_refs("sintesis(C-999–C-1001)"), ["C-999", "C-1000", "C-1001"])
        issues = dependency_issues([row("C-004", "sintesis(C-001–C-003)"), row("C-001"), row("C-003")])
        self.assertEqual([(x.kind, x.detail) for x in issues], [("missing", "Dependencia inexistente: C-002")])

    def test_cycles_are_rejected_independently_of_physical_order(self):
        records = [row("C-001", "sintesis(C-003)"), row("C-002", "sintesis(C-001)"), row("C-003", "sintesis(C-002)")]
        expected = dependency_issues(records)
        self.assertEqual(expected[0].kind, "cycle")
        for permuted in itertools.permutations(records):
            self.assertEqual(dependency_issues(permuted), expected)

    def test_diamond_is_not_a_cycle_and_unrelated_cycle_is_not_hidden(self):
        records = [row("C-001", "sintesis(C-002, C-003)"), row("C-002", "sintesis(C-004)"), row("C-003", "sintesis(C-004)"), row("C-004")]
        self.assertEqual(dependency_issues(records), [])
        records += [row("C-005", "sintesis(C-006)"), row("C-006", "sintesis(C-005)")]
        self.assertEqual(dependency_issues(records)[0].kind, "cycle")

    def test_long_chain_does_not_use_python_recursion(self):
        records = [row(f"C-{n:03d}", f"sintesis(C-{n+1:03d})") for n in range(1, 4000)] + [row("C-4000")]
        self.assertEqual(dependency_issues(records), [])
        records[-1]["Atribución"] = "sintesis(C-001)"
        self.assertEqual(dependency_issues(records)[0].kind, "cycle")

    def test_documentary_mentions_are_not_inferred_as_scientific_edges(self):
        records = [row("C-001", "glosa", Motivo="Historia de C-002"), row("C-002", "sintesis(C-001)")]
        self.assertEqual(dependency_issues(records), [])

    def test_all_four_node_graphs_agree_with_independent_topological_oracle(self):
        keys = [f"C-{number:03d}" for number in range(1, 5)]
        possible = [(source, target) for source in keys for target in keys if source != target]
        for mask in range(1 << len(possible)):
            edges = {pair for bit, pair in enumerate(possible) if mask & (1 << bit)}
            records = []
            for key in keys:
                refs = sorted(target for source, target in edges if source == key)
                records.append(row(key, f"sintesis({', '.join(refs)})" if refs else "expresa"))
            # Oráculo independiente por eliminación de nodos sin dependencias;
            # no comparte el DFS ni la detección de ciclos de producción.
            remaining = set(keys)
            while remaining:
                ready = {source for source in remaining if not any(
                    a == source and b in remaining for a, b in edges
                )}
                if not ready:
                    break
                remaining -= ready
            found = dependency_issues(records)
            self.assertEqual(bool(found), bool(remaining), f"grafo {mask}")
            self.assertEqual(found, dependency_issues(reversed(records)), f"orden {mask}")


if __name__ == "__main__":
    unittest.main()
