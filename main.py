import os
from dotenv import load_dotenv
import pandas as pd
import streamlit as st
from streamlit_folium import st_folium

from config import ACOConfig
from core.ant_algorithm import AntColonyOptimizer
from core.matrix_utils import build_distance_matrix
from data.coordinates import DEFAULT_LOCATIONS, fetch_coordinates_from_gmaps
from visual.plotting import build_route_map, plot_convergence

load_dotenv()


def get_api_key() -> str:
    try:
        if "GOOGLE_MAPS_API_KEY" in st.secrets:
            return str(st.secrets["GOOGLE_MAPS_API_KEY"]).strip()
    except Exception:
        pass
    return os.getenv("GOOGLE_MAPS_API_KEY", "").strip()


def main():
    st.set_page_config(
        page_title="Senaryo 8 - Isparta Drone Rota Optimizasyonu (ACO)",
        layout="wide",
    )
    st.title("Acil Durum Nakliye Dronu — En Kısa Rota Optimizasyonu (ACO)")
    st.caption(
        "Senaryo 8: Isparta Merkez Afet ve Acil Durum Toplanma Alanları | Öğrenci: Enes Ünal (2312721018)"
    )

    if "aco_result" not in st.session_state:
        st.session_state.aco_result = None

    api_key = get_api_key()

    with st.sidebar:
        st.header("ACO Parametreleri")
        num_ants = st.slider("Karınca Sayısı", min_value=5, max_value=100, value=25, step=5)
        num_iterations = st.slider("İterasyon Sayısı", min_value=10, max_value=300, value=80, step=10)
        alpha = st.slider("α (Feromon Etkisi)", min_value=0.1, max_value=5.0, value=1.0, step=0.1)
        beta = st.slider("β (Mesafe Sezgisel Etkisi)", min_value=0.1, max_value=6.0, value=2.5, step=0.1)
        evaporation = st.slider("Buharlaşma Oranı (ρ)", min_value=0.05, max_value=0.9, value=0.3, step=0.05)

        sync_gmaps = st.checkbox(
            "Google Maps Geocoding ile Koordinatları Güncelle",
            value=bool(api_key),
        )
        run_btn = st.button("Algoritmayı Başlat", type="primary", use_container_width=True)

    locations = [dict(loc) for loc in DEFAULT_LOCATIONS]
    if sync_gmaps and api_key:
        try:
            with st.spinner("Google Maps API üzerinden koordinatlar alınıyor..."):
                locations = fetch_coordinates_from_gmaps(locations, api_key)
        except Exception as exc:
            st.warning(f"Geocoding API uyarısı ({exc}). Varsayılan koordinatlar kullanılıyor.")

    st.subheader("Toplanma Alanları ve Koordinatlar")
    st.dataframe(pd.DataFrame(locations), use_container_width=True)

    if run_btn:
        cfg = ACOConfig(
            num_ants=num_ants,
            num_iterations=num_iterations,
            alpha=alpha,
            beta=beta,
            evaporation_rate=evaporation,
            start_index=0,
        )

        with st.spinner("Mesafe matrisi oluşturuluyor ve ACO çalıştırılıyor..."):
            dist_matrix, source_label = build_distance_matrix(
                locations, api_key if api_key else None
            )
            aco = AntColonyOptimizer(dist_matrix, cfg)
            result = aco.run()

        st.session_state.aco_result = {
            "route": result["best_route"],
            "best_dist": result["best_distance_km"],
            "history": result["convergence_history"],
            "source_label": source_label,
            "locations": locations,
        }

    saved = st.session_state.aco_result
    if saved is not None:
        route = saved["route"]
        best_dist = saved["best_dist"]
        history = saved["history"]
        source_label = saved["source_label"]
        saved_locations = saved["locations"]

        st.success(
            f"En Kısa Toplam Rota Mesafesi: **{best_dist:.2f} km** | Kaynak: *{source_label}*"
        )

        ordered_names = [f"{i+1}. {saved_locations[idx]['name']}" for i, idx in enumerate(route)]
        st.write("**Rota Sırası:**", " → ".join(ordered_names))

        col1, col2 = st.columns([1.2, 1.0])
        with col1:
            st.subheader("En Kısa Rota Haritası")
            route_map = build_route_map(saved_locations, route)
            st_folium(route_map, width=700, height=450, returned_objects=[])

        with col2:
            st.subheader("İterasyonlara Göre En Kısa Mesafe")
            fig = plot_convergence(history, save_path="figure/convergence.png")
            st.pyplot(fig)


if __name__ == "__main__":
    main()