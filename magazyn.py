import random
import pandas as pd

def generuj_towary(seed=42):
    rnd = random.Random(seed)

    produkty = [
        {"nazwa": "Cegła ceramiczna", "cena": 2.50},
        {"nazwa": "Cement portlandzki", "cena": 25.00},
        {"nazwa": "Gips szpachlowy", "cena": 35.00},
        {"nazwa": "Piasek budowlany", "cena": 45.00},
        {"nazwa": "Wapno hydratyzowane", "cena": 22.00},
        {"nazwa": "Styropian grafitowy", "cena": 18.00},
        {"nazwa": "Wełna mineralna", "cena": 65.00},
        {"nazwa": "Płyta gipsowo-kartonowa", "cena": 30.00}
    ]

    dane = []

    for prod in produkty:
        stan = rnd.randint(5, 50)
        dane.append({
            "nazwa": prod["nazwa"],
            "liczba": stan,
            "cena": prod["cena"],
            "wartosc": round(stan * prod["cena"], 2)
        })

    return pd.DataFrame(dane)


def przyjecie(df: pd.DataFrame, nazwa: str, n: int) -> pd.DataFrame:
    if n <= 0:
        raise ValueError("Ilość przyjmowanego towaru musi być większa od zera.")

    df_copy = df.copy()
    nazwa = nazwa.strip()

    maska = df_copy["nazwa"].str.lower() == nazwa.lower()

    if maska.any():
        idx = df_copy[maska].index[0]
        df_copy.loc[idx, "liczba"] += n
    else:
        nowy_wiersz = pd.DataFrame([{
            "nazwa": nazwa,
            "liczba": n,
            "cena": 0.00,
            "wartosc": 0.00
        }])
        df_copy = pd.concat([df_copy, nowy_wiersz], ignore_index=True)

    df_copy["wartosc"] = (df_copy["liczba"] * df_copy["cena"]).round(2)

    return df_copy


def wydanie(df: pd.DataFrame, nazwa: str, n: int) -> pd.DataFrame:
    if n <= 0:
        raise ValueError("Ilość wydawanego towaru musi być większa od zera.")

    df_copy = df.copy()
    nazwa = nazwa.strip().lower()

    maska = df_copy["nazwa"].str.lower() == nazwa

    if not maska.any():
        raise ValueError(f"Błąd: Towaru '{nazwa}' nie ma w magazynie.")

    idx = df_copy[maska].index[0]
    obecny_stan = df_copy.loc[idx, "liczba"]

    if obecny_stan < n:
        raise ValueError(
            f"Błąd: Niewystarczająca ilość towaru. "
            f"Dostępne: {obecny_stan}, żądane: {n}."
        )

    df_copy.loc[idx, "liczba"] -= n
    df_copy["wartosc"] = (df_copy["liczba"] * df_copy["cena"]).round(2)

    return df_copy


def raport_niskich_stanow(df: pd.DataFrame, prog: int = 10):
    return df[df["liczba"] < prog].copy()
