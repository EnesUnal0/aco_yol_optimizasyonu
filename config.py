from dataclasses import dataclass


@dataclass
class ACOConfig:
    num_ants: int = 25
    num_iterations: int = 80
    alpha: float = 1.0
    beta: float = 2.5
    evaporation_rate: float = 0.3
    q: float = 100.0
    start_index: int = 0
    random_seed: int | None = 42