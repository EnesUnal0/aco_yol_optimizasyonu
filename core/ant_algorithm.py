import numpy as np
from config import ACOConfig


class AntColonyOptimizer:
    def __init__(self, distance_matrix: np.ndarray, config: ACOConfig):
        self.dist = np.array(distance_matrix, dtype=float)
        self.cfg = config
        self.n = self.dist.shape[0]
        self.pheromone = np.ones((self.n, self.n), dtype=float)
        self.rng = np.random.default_rng(config.random_seed)

        with np.errstate(divide="ignore", invalid="ignore"):
            self.heuristic = np.where(self.dist > 0, 1.0 / self.dist, 0.0)

    def _route_distance(self, route: list[int]) -> float:
        total = 0.0
        for idx in range(len(route) - 1):
            total += self.dist[route[idx], route[idx + 1]]
        return float(total)

    def _select_next_city(self, current: int, unvisited: set[int]) -> int:
        candidates = list(unvisited)
        weights = np.array(
            [
                (self.pheromone[current, nxt] ** self.cfg.alpha)
                * (self.heuristic[current, nxt] ** self.cfg.beta)
                for nxt in candidates
            ],
            dtype=float,
        )
        total_w = weights.sum()
        if total_w <= 0 or not np.isfinite(total_w):
            return int(self.rng.choice(candidates))

        probs = weights / total_w
        return int(self.rng.choice(candidates, p=probs))

    def run(self) -> dict:
        best_route: list[int] = []
        best_distance = float("inf")
        history: list[float] = []
        start = self.cfg.start_index % self.n

        for _ in range(self.cfg.num_iterations):
            all_routes: list[tuple[list[int], float]] = []

            for _ in range(self.cfg.num_ants):
                current = start
                unvisited = set(range(self.n)) - {start}
                route = [current]

                while unvisited:
                    nxt = self._select_next_city(current, unvisited)
                    route.append(nxt)
                    unvisited.remove(nxt)
                    current = nxt

                route.append(start)
                dist = self._route_distance(route)
                all_routes.append((route, dist))

                if dist < best_distance:
                    best_distance = dist
                    best_route = route

            self.pheromone *= (1.0 - self.cfg.evaporation_rate)
            self.pheromone = np.maximum(self.pheromone, 1e-6)

            for route, dist in all_routes:
                if dist > 0 and np.isfinite(dist):
                    deposit = self.cfg.q / dist
                    for idx in range(len(route) - 1):
                        u, v = route[idx], route[idx + 1]
                        self.pheromone[u, v] += deposit
                        self.pheromone[v, u] += deposit

            history.append(best_distance)

        return {
            "best_route": best_route,
            "best_distance_km": best_distance,
            "convergence_history": history,
        }