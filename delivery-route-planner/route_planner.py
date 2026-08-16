"""Biblioteca e interface de linha de comando para rotas de entrega."""

from __future__ import annotations

import argparse
import csv
import heapq
from dataclasses import dataclass
from pathlib import Path


class RouteError(ValueError):
    """Entrada inválida para a construção de uma rota."""


@dataclass(frozen=True)
class Route:
    stops: tuple[str, ...]
    cost: float


class WeightedGraph:
    def __init__(self) -> None:
        self._edges: dict[str, dict[str, float]] = {}

    def add_connection(self, origin: str, destination: str, cost: float) -> None:
        if not origin.strip() or not destination.strip():
            raise RouteError("origin and destination are required")
        if cost < 0:
            raise RouteError("Dijkstra does not support negative costs")
        self._edges.setdefault(origin, {})[destination] = cost
        self._edges.setdefault(destination, {})[origin] = cost

    def shortest_route(self, origin: str, destination: str) -> Route | None:
        if origin not in self._edges or destination not in self._edges:
            return None

        queue: list[tuple[float, str, tuple[str, ...]]] = [(0.0, origin, (origin,))]
        cheapest: dict[str, float] = {origin: 0.0}
        while queue:
            cost, current, stops = heapq.heappop(queue)
            if cost != cheapest[current]:
                continue
            if current == destination:
                return Route(stops, cost)
            for neighbor, edge_cost in self._edges[current].items():
                candidate = cost + edge_cost
                if candidate < cheapest.get(neighbor, float("inf")):
                    cheapest[neighbor] = candidate
                    heapq.heappush(queue, (candidate, neighbor, (*stops, neighbor)))
        return None


def load_graph(csv_path: str | Path) -> WeightedGraph:
    graph = WeightedGraph()
    with Path(csv_path).open(newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        required = {"origem", "destino", "custo"}
        if reader.fieldnames is None or not required.issubset(reader.fieldnames):
            raise RouteError("CSV must include origem,destino,custo headers")
        for line, row in enumerate(reader, start=2):
            try:
                graph.add_connection(row["origem"], row["destino"], float(row["custo"]))
            except (TypeError, ValueError) as error:
                raise RouteError(f"invalid row at line {line}") from error
    return graph


def main() -> int:
    parser = argparse.ArgumentParser(description="Find the least-cost delivery route")
    parser.add_argument("csv_file")
    parser.add_argument("origin")
    parser.add_argument("destination")
    args = parser.parse_args()
    route = load_graph(args.csv_file).shortest_route(args.origin, args.destination)
    if route is None:
        print("No route found")
        return 2
    print(f"Route: {' -> '.join(route.stops)}")
    print(f"Cost: {route.cost:.2f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
