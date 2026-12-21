import streamlit as st
import pandas as pd
import sys
# Dodajemy lokalną ścieżkę, aby import działał w środowisku Colab
if '.' not in sys.path:
    sys.path.append('.')

import magazyn

# 1. Inicjalizacja danych w sesji
if "towary" not in st.session_state:
    st.session_state["towary"] = magazyn.generuj_towary(seed=42)

st.set_page_config(page_title="System Magazynowy", page_icon="📦", layout="centered")

st.title("📦 System Zarządzania Magazynem Budowlanym")
st.write("Etap 1: Praca w pamięci aplikacji (bez trwałego zapisu).")

# 2. Formularz operacji magazynowych
st.subheader("📥/📤 Panel Operacji")
with st.form("formularz_operacji"):
    typ_operacji = st.selectbox("Wybierz typ operacji:", ["Przyjęcie", "Wydanie"])
    
    # Lista podpowiedzi dla łatwiejszego wyboru istniejących towarów
    lista_towarow = list(st.session_state["towary"]["nazwa"].values)
    wybrany_towar = st.selectbox("Wybierz istniejący towar (lub wpisz nowy poniżej przy przyjęciu):", [""] + lista_towarow)
    nowy_towar = st.text_input("Wpisz nazwę nowego towaru (tylko przy przyjęciu):")
    
    ilosc = st.number_input("Ilość:", min_value=1, value=1, step=1)
    
    submit_button = st.form_submit_button("Wykonaj operację")

# 3. Obsługa logiki formularza po zatwierdzeniu
if submit_button:
    # Ustalamy nazwę towaru
    nazwa_finalna = nowy_towar.strip() if nowy_towar.strip() != "" else wybrany_towar
    
    if not nazwa_finalna:
        st.error("Musisz wybrać lub wpisać nazwę towaru!")
    else:
        try:
            if typ_operacji == "Przyjęcie":
                st.session_state["towary"] = magazyn.przyjecie(st.session_state["towary"], nazwa_finalna, ilosc)
                st.success(f"Pomyślnie przyjęto {ilosc} szt. towaru: '{nazwa_finalna}'")
            elif typ_operacji == "Wydanie":
                st.session_state["towary"] = magazyn.wydanie(st.session_state["towary"], nazwa_finalna, ilosc)
                st.success(f"Pomyślnie wydano {ilosc} szt. towaru: '{nazwa_finalna}'")
        except ValueError as e:
            st.error(str(e))

# 4. Wyświetlanie aktualnego stanu
st.subheader("📊 Aktualny stan magazynu")
st.dataframe(st.session_state["towary"], use_container_width=True)

# 5. Dodatkowa funkcjonalność (Raport niskich stanów)
st.subheader("⚠️ Towary wymagające zamówienia (Stan < 10)")
niskie_stany = magazyn.raport_niskich_stanow(st.session_state["towary"], prog=10)
if not niskie_stany.empty:
    st.warning("Poniższe towary kończą się na magazynie!")
    st.dataframe(niskie_stany, use_container_width=True)
else:
    st.info("Wszystkie towary posiadają bezpieczny zapas (minimum 10 sztuk).")
