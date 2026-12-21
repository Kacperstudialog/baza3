# Wyświetlanie wartości produktów
st.subheader("💰 Wartość produktów")

st.dataframe(
    st.session_state["towary"],
    use_container_width=True
)

# Całkowita wartość magazynu
wartosc_magazynu = st.session_state["towary"]["wartosc"].sum()

st.metric(
    label="Łączna wartość magazynu",
    value=f"{wartosc_magazynu:,.2f} zł"
)
