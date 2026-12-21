import random
import pandas as pd

def generuj_towary(seed=42) -> pd.DataFrame:
    """
    Generuje początkowy stan magazynu dla materiałów budowlanych.
    Używa stałego seedu, aby wyniki były powtarzalne.
    """
    rnd = random.Random(seed)
    produkty = [
        "Cegła ceramiczna",
        "Cement portlandzki",
        "Gips szpachlowy",
        "Piasek budowlany",
        "Wapno hydratyzowane",
        "Styropian grafitowy",
        "Wełna mineralna",
        "Płyta gipsowo-kartonowa"
    ]
    
    dane = []
    for prod in produkty:
        # Losowy stan początkowy od 5 do 50 sztuk
        stan = rnd.randint(5, 50)
        dane.append({"nazwa": prod, "liczba": stan})
        
    return pd.DataFrame(dane)

def przyjecie(df: pd.DataFrame, nazwa: str, n: int) -> pd.DataFrame:
    """
    Przyjmuje towar do magazynu. Zwraca nowy DataFrame.
    """
    if n <= 0:
        raise ValueError("Ilość przyjmowanego towaru musi być większa od zera.")
        
    df_copy = df.copy()
    nazwa_znormalizowana = nazwa.strip()
    
    # Sprawdzenie czy towar już istnieje w magazynie
    maska = df_copy["nazwa"].str.lower() == nazwa_znormalizowana.lower()
    if maska.any():
        idx = df_copy[maska].index[0]
        # Bezpieczna modyfikacja wartości w pandas bez chain assignment
        df_copy.loc[idx, "liczba"] += n
    else:
        # Dodanie nowego wiersza za pomocą pd.concat
        nowy_wiersz = pd.DataFrame([{"nazwa": nazwa_znormalizowana, "liczba": n}])
        df_copy = pd.concat([df_copy, nowy_wiersz], ignore_index=True)
        
    return df_copy

def wydanie(df: pd.DataFrame, nazwa: str, n: int) -> pd.DataFrame:
    """
    Wydaje towar z magazynu. Zgłasza ValueError przy braku towaru lub zbyt niskim stanie.
    """
    if n <= 0:
        raise ValueError("Ilość wydawanego towaru musi być większa od zera.")
        
    df_copy = df.copy()
    nazwa_znormalizowana = nazwa.strip().lower()
    
    maska = df_copy["nazwa"].str.lower() == nazwa_znormalizowana
    if not maska.any():
        raise ValueError(f"Błąd: Towaru '{nazwa}' nie ma w magazynie.")
        
    idx = df_copy[maska].index[0]
    obecny_stan = df_copy.loc[idx, "liczba"]
    
    if obecny_stan < n:
        raise ValueError(f"Błąd: Niewystarczająca ilość towaru. Dostępne: {obecny_stan}, żądane: {n}.")
        
    df_copy.loc[idx, "liczba"] -= n
    return df_copy

def raport_niskich_stanow(df: pd.DataFrame, prog: int = 10) -> pd.DataFrame:
    """
    Dodatkowa funkcja: Zwraca tabelę z towarami, których stan spadł poniżej progu alarmowego.
    """
    return df[df["liczba"] < prog].copy()
