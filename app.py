import streamlit as st
import pandas as pd
import altair as alt

st.set_page_config(page_title="Dashboard Vendedores", page_icon="📊", layout="wide")

# ✅ CARGA DIRECTA DEL ARCHIVO DESDE RUTA LOCAL
df = pd.read_excel("vendedores.xlsx")

# Crear columna con nombre completo
df["VENDEDOR"] = df["NOMBRE"] + " " + df["APELLIDO"]

# Sidebar filtros
st.sidebar.header("Filtros")
regiones = sorted(df["REGION"].unique())
region_sel = st.sidebar.multiselect("Seleccionar región:", regiones, default=regiones)
vendedor_sel = st.sidebar.selectbox("Seleccionar vendedor:", sorted(df["VENDEDOR"].unique()))

# Aplicar filtros
df_f = df[df["REGION"].isin(region_sel)]

# Título
st.title("📊 Dashboard de Vendedores")

# Tabla filtrada
st.subheader("📋 Tabla filtrada")
st.dataframe(df_f, use_container_width=True)

st.divider()

# Gráficas
st.subheader("📈 Gráficas")

col1, col2 = st.columns(2)

with col1:
    unidades = df_f.groupby("REGION")["UNIDADES VENDIDAS"].sum().reset_index()
    st.altair_chart(
        alt.Chart(unidades).mark_bar().encode(
            x="REGION",
            y="UNIDADES VENDIDAS",
            tooltip=["REGION", "UNIDADES VENDIDAS"]
        ),
        use_container_width=True
    )

with col2:
    ventas = df_f.groupby("REGION")["VENTAS TOTALES"].sum().reset_index()
    st.altair_chart(
        alt.Chart(ventas).mark_bar().encode(
            x="REGION",
            y="VENTAS TOTALES",
            tooltip=["REGION", "VENTAS TOTALES"]
        ),
        use_container_width=True
    )

st.subheader("🥧 Participación por ventas")
pct = df_f.groupby("REGION")["PORCENTAJE DE VENTAS"].mean().reset_index()
st.altair_chart(
    alt.Chart(pct).mark_arc().encode(
        theta="PORCENTAJE DE VENTAS",
        color="REGION",
        tooltip=["REGION", "PORCENTAJE DE VENTAS"]
    ),
    use_container_width=True
)

st.divider()

# Detalle vendedor
st.subheader("🧑‍💼 Detalle del vendedor")
df_v = df[df["VENDEDOR"] == vendedor_sel]
st.dataframe(df_v, use_container_width=True)

st.caption("© Hecho con Streamlit — Trabajo individual TEC")
