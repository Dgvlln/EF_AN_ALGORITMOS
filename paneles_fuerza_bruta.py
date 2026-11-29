def paneles_fuerza_bruta(v, i, k, contador):
    """Maxima ganancia usando solo los primeros i locales. contador[0] cuenta las llamadas."""
    contador[0] += 1                      # cuenta las llamadas
    if i <= 0:
        return 0
    sin_panel = paneles_fuerza_bruta(v, i - 1, k, contador)
    con_panel = v[i - 1] + paneles_fuerza_bruta(v, i - k - 1, k, contador)
    return max(sin_panel, con_panel)


def leer_datos():
    while True:
        try:
            n = int(input("Numero de locales: "))
            if n >= 1:
                break
            print("Debe haber al menos 1 local.")
        except ValueError:
            print("Escribe un numero entero.")
    v = []
    for i in range(1, n + 1):
        while True:
            try:
                v.append(int(input(f"Ganancia del local {i}: ")))
                break
            except ValueError:
                print("Escribe un numero entero.")
    while True:
        try:
            k = int(input("k (locales vacios minimos entre paneles): "))
            if k >= 0:
                return v, k
            print("k no puede ser negativo.")
        except ValueError:
            print("Escribe un numero entero.")


if __name__ == "__main__":
    v, k = leer_datos()
    if len(v) > 25:
        print("Aviso: con mas de 25 locales la fuerza bruta puede tardar muchisimo.")
    contador = [0]
    ganancia = paneles_fuerza_bruta(v, len(v), k, contador)
    print("Ganancias:", v, "| k =", k)
    print("Ganancia maxima:", ganancia)
    print("Llamadas recursivas:", contador[0])
