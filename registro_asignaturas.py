import streamlit as st
import pandas as pd

asignaturas = {
    "Matemática I": {
        "Código": "MAT101",
        "Campus": "Choluteca",
        "Aula": "A-101",
        "Maestro": "Lic. Rocha Pérez",
        "Hora Inicio": "08:00",
        "Hora Final": "10:00"
    },
    "Programación I": {
        "Código": "INF102",
        "Campus": "Tegusigalpa",
        "Aula": "Lab-3",
        "Maestro": "Ing. Maely López",
        "Hora Inicio": "10:00",
        "Hora Final": "12:00"
    },
    "Base de Datos": {
        "Código": "INF201",
        "Campus": "Santa Barbara",
        "Aula": "Lab-1",
        "Maestro": "Ing. Carlos Mejía",
        "Hora Inicio": "13:00",
        "Hora Final": "15:00"
    },
    "Física I": {
        "Código": "FIS110",
        "Campus": "El progreso",
        "Aula": "B-202",
        "Maestro": "Lic. Day Torres",
        "Hora Inicio": "07:00",
        "Hora Final": "09:00"
    },
    "Contabilidad": {
        "Código": "ADM105",
        "Campus": "Tegusigalpa",
        "Aula": "C-303",
        "Maestro": "Lic. Noe Díaz",
        "Hora Inicio": "15:00",
        "Hora Final": "17:00"
    }
}

if "registro" not in st.session_state:
    st.session_state.registro = pd.DataFrame(
        columns=[
            "Asignatura", "Código", "Campus",
            "Fecha Registro", "Hora Inicio", "Hora Final",
            "Aula", "Maestro"
        ]
    )


st.title("📚 Registro de Asignaturas Matriculadas")


with st.form("form_asignatura", clear_on_submit=True):
    asignatura = st.selectbox(
        "Seleccione la asignatura",
        list(asignaturas.keys())
    )

    fecha = st.date_input("Fecha de registro")

    registrar = st.form_submit_button("Registrar asignatura")

if registrar:
    datos = asignaturas[asignatura]

    nueva_fila = {
        "Asignatura": asignatura,
        "Código": datos["Código"],
        "Campus": datos["Campus"],
        "Fecha Registro": fecha,
        "Hora Inicio": datos["Hora Inicio"],
        "Hora Final": datos["Hora Final"],
        "Aula": datos["Aula"],
        "Maestro": datos["Maestro"]
    }

    st.session_state.registro = pd.concat(
        [st.session_state.registro, pd.DataFrame([nueva_fila])],
        ignore_index=True
    )

    st.success("Asignatura registrada correctamente")

st.subheader("📊 Reporte de Asignaturas Matriculadas")
st.dataframe(st.session_state.registro, use_container_width=True)


campus = st.selectbox(
    "Filtrar por campus",
    ["Todos"] + list(st.session_state.registro["Campus"].unique())
)

if campus != "Todos":
    st.dataframe(
        st.session_state.registro[
            st.session_state.registro["Campus"] == campus
        ],
        use_container_width=True
    )
