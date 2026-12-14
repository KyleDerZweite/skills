"""Small deterministic checks using only the Python standard library."""

import unittest


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def project(matrix, probe):
    return tuple(dot(row, probe) for row in matrix)


class InterventionChecks(unittest.TestCase):
    def test_overlap_and_restore(self):
        original = ((1, 0), (0, 1))
        x, d = (1, 0), (0, 0.25)
        probes = [x, (0, 1), (1, 1)]
        baseline = [project(original, z) for z in probes]
        weights = [list(row) for row in original]
        for i, shift in enumerate(d):
            for j, value in enumerate(x):
                weights[i][j] += shift * value / dot(x, x)
        for z, expected in zip(probes, [d, (0, 0), d], strict=True):
            self.assertEqual(project(weights, z), tuple(map(sum, zip(z, expected))))
        weights[:] = original
        self.assertEqual([project(weights, z) for z in probes], baseline)

    def test_energy_ignores_cancellation(self):
        tokens = [(1, 1), (2, 2)]
        weights = ((1, -1), (2, -2))
        energies = [
            dot(xs, xs) * dot(column, column)
            for xs, column in zip(zip(*tokens), zip(*weights), strict=True)
        ]
        self.assertEqual(energies, [25, 25])
        self.assertEqual([project(weights, z) for z in tokens], [(0, 0)] * 2)

    def test_veto_on_double_miss(self):
        cases = [("a", "A", "A"), ("b", "B", "B"), ("C", "c", "C"),
                 ("thirteen", "thirty", "13")]
        wins = sum(a != ref == b for a, b, ref in cases)
        losses = sum(a == ref != b for a, b, ref in cases)
        self.assertEqual((wins, losses), (2, 1))
        numbers = {"13": 13, "thirteen": 13, "thirty": 30}
        vetoes = [ref for a, b, ref in cases if ref in numbers
                  and numbers.get(a) == numbers[ref] != numbers.get(b)]
        self.assertEqual(vetoes, ["13"])


if __name__ == "__main__":
    unittest.main()
