import streamlit as st
import pandas as pd
import os
from datetime import date

# Configuración visual
st.set_page_config(page_title="Ventas Camisetas", page_icon="👕", layout="centered")

st.title("👕 Control de Ventas - CortaAlPie ")

# --- BASE DE DATOS SIMPLE ---
archivo = "datos_ventas.csv"

if not os.path.exists(archivo):
    df_vacio = pd.DataFrame(columns=["Cliente", "Fecha", "Precio", "Pagado"])
    df_vacio.to_csv(archivo, index=False)

# --- FORMULARIO DE ENTRADA ---
with st.expander("➕ Registrar Nueva Venta", expanded=False):
    with st.form("formulario", clear_on_submit=True):
        nombre = st.text_input("Nombre del cliente")
        precio = st.number_input("Precio (€)", min_value=0.0, step=0.5)
        fecha = st.date_input("Fecha", date.today())
        pagado = st.checkbox("¿Está pagado ya?")
        
        enviado = st.form_submit_button("Guardar Venta")

if enviado and nombre:
    nueva_linea = pd.DataFrame([[nombre, str(fecha), precio, pagado]], 
                               columns=["Cliente", "Fecha", "Precio", "Pagado"])
    nueva_linea.to_csv(archivo, mode='a', header=False, index=False)
    st.success("¡Venta guardada!")
    st.rerun()

# --- TABLA INTERACTIVA (EDICIÓN Y BORRADO) ---
st.subheader("Historial de Ventas")

df = pd.read_csv(archivo)

# LÍNEA MÁGICA: Convertimos la columna Fecha a tipo fecha real
df["Fecha"] = pd.to_datetime(df["Fecha"]).dt.date

# Ahora ya no dará error el data_editor
df_editado = st.data_editor(
    df, 
    use_container_width=True, 
    num_rows="dynamic",
    column_config={
        "Pagado": st.column_config.CheckboxColumn("¿Pagado?", default=False),
        "Precio": st.column_config.NumberColumn("Precio (€)", format="%.2f"),
        "Fecha": st.column_config.DateColumn("Fecha")
    }
)

# Botón para guardar cambios
if st.button("💾 Guardar cambios en la tabla"):
    df_editado.to_csv(archivo, index=False)
    st.success("¡Base de datos actualizada correctamente!")
    st.rerun()

# --- TOTALES ---
st.divider()
if not df_editado.empty:
    total_pasta = df_editado["Precio"].sum()
    total_cobrado = df_editado[df_editado["Pagado"] == True]["Precio"].sum()
    
    col1, col2 = st.columns(2)
    col1.metric(label="Total Ventas", value=f"{total_pasta} €")
    col2.metric(label="Cobrado Real", value=f"{total_cobrado} €")
else:
    st.write("No hay datos todavía.")