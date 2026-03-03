from __future__ import annotations


def division(a: float, b: float) -> float:
    """
    Retourne a / b.
    Lève ZeroDivisionError si b == 0.
    """
    if b == 0:
        raise ZeroDivisionError("division par zéro")
    return float(a / b)


def puissance(a: float, n: int) -> float:
    """
    Retourne a**n.
    Lève ValueError si n < 0.
    """
    if n < 0:
        raise ValueError("n doit être >= 0")
    return float(a ** n)


def moyenne(notes: list[float]) -> float:
    """
    Retourne la moyenne d'une liste de notes.
    Lève ValueError si la liste est vide.
    """
    if len(notes) == 0:
        raise ValueError("la liste de notes est vide")
    return float(sum(notes) / len(notes))