from pathlib import Path
import folium
import matplotlib.pyplot as plt


def plot_convergence(history: list[float], save_path: str | None = "figure/convergence.png"):
    fig, ax = plt.subplots(figsize=(8, 4))
    iterations = list(range(1, len(history) + 1))
    ax.plot(iterations, history, marker="o", markersize=3, linewidth=2)
    ax.set_title("ACO İterasyonlara Göre En Kısa Mesafe Değişimi")
    ax.set_xlabel("İterasyon")
    ax.set_ylabel("En Kısa Mesafe (km)")
    ax.grid(True, linestyle="--", alpha=0.5)
    plt.tight_layout()

    if save_path:
        Path(save_path).parent.mkdir(parents=True, exist_ok=True)
        plt.savefig(save_path, dpi=150)
    return fig


def build_route_map(locations: list[dict], route: list[int]) -> folium.Map:
    start_loc = locations[route[0]]
    fmap = folium.Map(location=[start_loc["lat"], start_loc["lng"]], zoom_start=13)

    ordered_coords = []
    for step_idx, loc_idx in enumerate(route):
        loc = locations[loc_idx]
        coord = (loc["lat"], loc["lng"])
        ordered_coords.append(coord)

        is_start = step_idx == 0
        color = "red" if is_start else "blue"
        label = f"{step_idx + 1}. {loc['name']}"

        folium.Marker(
            location=coord,
            popup=label,
            tooltip=label,
            icon=folium.Icon(color=color, icon="flag" if is_start else "info-sign"),
        ).add_to(fmap)

    folium.PolyLine(
        locations=ordered_coords,
        color="#e63946",
        weight=4,
        opacity=0.85,
        tooltip="En Kısa Drone Rotası",
    ).add_to(fmap)

    return fmap