"""
Paneles publicitarios en una avenida - VERSION FUERZA BRUTA

n locales alineados, cada uno deja una ganancia v[i] si se instala un panel.
Entre dos paneles debe haber al menos k locales vacios. Se busca la maxima ganancia.

Idea: en el local i hay dos opciones y se prueban TODAS (recursion sin guardar nada):
    - no instalar panel  -> se resuelve con los i - 1 locales anteriores
    - instalar panel     -> v[i] + lo mejor con los locales hasta i - k - 1

Ejecutar:  python paneles_fuerza_bruta.py
"""


def paneles_fuerza_bruta(v, i, k, contador):
    """Maxima ganancia usando solo los primeros i locales. contador[0] cuenta las llamadas."""
    contador[0] += 1                      # cuenta las llamadas
    if i <= 0:
        return 0
    sin_panel = paneles_fuerza_bruta(v, i - 1, k, contador)
    con_panel = v[i - 1] + paneles_fuerza_bruta(v, i - k - 1, k, contador)
    return max(sin_panel, con_panel)


if __name__ == "__main__":
    v = [6, 7, 1, 30, 8, 2, 4]
    k = 2
    contador = [0]
    ganancia = paneles_fuerza_bruta(v, len(v), k, contador)
    print("Ganancias:", v, "| k =", k)
    print("Ganancia maxima:", ganancia)
    print("Llamadas recursivas:", contador[0])
