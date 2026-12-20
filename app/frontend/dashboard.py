import streamlit as st
import pandas as pd
import requests
import folium
from streamlit_folium import st_folium

st.set_page_config(page_title="RailAI Control", page_icon="🚄", layout="wide")
API_URL = st.sidebar.text_input("URL de la API", "http://localhost:8000")

st.markdown("""
<style>
.stApp {background: #0b1220; color: #e5edf7;}
[data-testid="stMetric"] {
    background: #152238;
    padding: 14px;
    border-radius: 12px;
    border: 1px solid #263852;
}
div[data-testid="stDataFrame"] {
    border: 1px solid #263852;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)

st.title("🚄 RailAI Control")
st.caption("Centro de control ferroviario asistido por IA · Monitorización informativa, no operativa")
refresh = st.sidebar.button("↻ Actualizar datos")
try:
    response = requests.get(f"{API_URL}/api/network", params={"refresh": refresh}, timeout=25)
    response.raise_for_status()
    data = response.json()
except Exception as exc:
    st.error(f"No se puede conectar con la API ({exc}). Inicia uvicorn en otra terminal.")
    st.stop()

trains = data.get("trains", [])
incidents = data.get("incidents", [])
alerts = data.get("alerts", [])
delayed = [t for t in trains if t.get("delay_minutes", 0) >= 5]
critical = [a for a in alerts if a.get("level") == "critical"]

if data.get("warning"):
    st.warning(data["warning"])
st.info(f"Fuente: {data.get('source')} · {data.get('attribution')}")
c1,c2,c3,c4 = st.columns(4)
c1.metric("Trenes procesados", len(trains))
c2.metric("Con retraso ≥5 min", len(delayed))
c3.metric("Alertas detectadas", len(alerts))
c4.metric("Incidencias de fuente", len(incidents))

left, right = st.columns([1.5,1])
with left:
    st.subheader("Mapa de trenes")
    m = folium.Map(location=[40.2,-3.7], zoom_start=5, tiles="CartoDB dark_matter")
    for t in trains:
        lat, lon = t.get("latitude"), t.get("longitude")
        if lat is None or lon is None:
            continue
        delay = int(t.get("delay_minutes",0))
        color = "red" if delay >= 30 else "orange" if delay >= 15 else "blue" if delay >= 5 else "green"
        folium.CircleMarker([lat,lon], radius=7, color=color, fill=True, fill_opacity=.85,
            popup=f"{t.get('id')} · {t.get('origin')} → {t.get('destination')} · {delay} min").add_to(m)
    st_folium(m, height=480, use_container_width=True)
with right:
    st.subheader("Alertas prioritarias")
    if not alerts:
        st.success("No hay alertas de retraso según los umbrales configurados.")
    for alert in alerts[:12]:
        label = "🔴" if alert["level"]=="critical" else "🟠" if alert["level"]=="high" else "🟡"
        st.markdown(f"**{label} {alert['title']}**")
        st.caption(alert["description"])
    st.subheader("Incidencias publicadas")
    if not incidents:
        st.write("La fuente no ha devuelto incidencias.")
    for inc in incidents[:8]:
        st.markdown(f"**{inc['title']}**")
        st.caption(f"{inc['location']} · {inc['source']}")

st.divider()
st.subheader("Trenes en circulación")
if trains:
    df = pd.DataFrame(trains)
    cols = ["id","product","operator","origin","destination","next_station","delay_minutes","estimated"]
    st.dataframe(df[[c for c in cols if c in df.columns]], use_container_width=True, hide_index=True)
else:
    st.info("No hay trenes en el conjunto recibido.")

st.divider()
st.subheader("🤖 Asistente RailAI")
question = st.text_area("Pregunta sobre el estado de la red o documentación", placeholder="¿Qué trenes presentan los mayores retrasos?")
if st.button("Consultar asistente", type="primary", disabled=len(question.strip()) < 3):
    with st.spinner("Analizando datos y recuperando documentación..."):
        try:
            answer = requests.post(f"{API_URL}/api/chat", json={"question":question}, timeout=90)
            answer.raise_for_status()
            result = answer.json()
            st.markdown(result["answer"])
            if result.get("sources"):
                st.markdown("**Fuentes documentales recuperadas**")
                for source in result["sources"]:
                    st.caption(f"{source['source']} · {source['reference']} · {source['text'][:450]}")
            st.caption(f"Modelo: {result.get('model')} · Latencia: {result.get('latency_seconds')} s")
        except Exception as exc:
            st.error(f"No se pudo completar la consulta: {exc}")

with st.expander("Seguimiento del sistema"):
    st.write("API de métricas Prometheus: http://localhost:8000/metrics")
    st.write("Documentación interactiva: http://localhost:8000/docs")
    st.write("Última actualización declarada por la fuente:", data.get("updated_at") or "No disponible")
