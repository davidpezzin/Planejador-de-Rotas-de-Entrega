import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from route_planner import RouteError, WeightedGraph, load_graph


class WeightedGraphTests(unittest.TestCase):
    def setUp(self) -> None:
        self.graph = WeightedGraph()
        self.graph.add_connection("A", "B", 4)
        self.graph.add_connection("A", "C", 1)
        self.graph.add_connection("C", "B", 2)
        self.graph.add_connection("B", "D", 1)

    def test_finds_lowest_cost_route(self) -> None:
        route = self.graph.shortest_route("A", "D")
        self.assertEqual(("A", "C", "B", "D"), route.stops)
        self.assertEqual(4, route.cost)

    def test_returns_none_for_unreachable_stop(self) -> None:
        self.assertIsNone(self.graph.shortest_route("A", "Missing"))

    def test_rejects_negative_cost(self) -> None:
        with self.assertRaises(RouteError):
            self.graph.add_connection("A", "B", -1)

    def test_loads_sample_csv(self) -> None:
        graph = load_graph(Path(__file__).parents[1] / "data" / "sample_edges.csv")
        self.assertEqual(10, graph.shortest_route("Centro", "Aeroporto").cost)
