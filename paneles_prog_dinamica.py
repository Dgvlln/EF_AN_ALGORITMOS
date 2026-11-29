def paneles_prog_dinamica(v, k):
    n = len(v)
    f = [0] * (n + 1)             # f[i] = mejor ganancia con los primeros i locales
    decision = [False] * (n + 1)  # True si en el local i se instala panel

    for i in range(1, n + 1):
        sin_panel = f[i - 1]
        previo = max(i - k - 1, 0)
        con_panel = v[i - 1] + f[previo]
        if con_panel > sin_panel:
            f[i] = con_panel
            decision[i] = True
        else:
            f[i] = sin_panel

    # Reconstrucción de los locales elegidos
    elegidos = []
    i = n
    while i >= 1:
        if decision[i]:
            elegidos.append(i)
            i -= k + 1
        else:
            i -= 1
    elegidos.reverse()
    return f, decision, elegidos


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
    f, decision, elegidos = paneles_prog_dinamica(v, k)
    print("Ganancias:", v, "| k =", k)
    print("Ganancia maxima:", f[len(v)])
    print("Locales con panel:", elegidos)
    print(f"\n{'i':>3} {'v[i]':>6} {'f[i]':>6}   decision")
    for i in range(1, len(v) + 1):
        print(f"{i:>3} {v[i - 1]:>6} {f[i]:>6}   {'INSTALAR' if decision[i] else 'omitir'}")
