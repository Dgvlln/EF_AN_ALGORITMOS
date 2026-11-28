"""
Paneles publicitarios en una avenida - VERSION PROGRAMACION DINAMICA (tabla bottom-up)

f[i] = maxima ganancia usando solo los primeros i locales
f[i] = max( f[i-1] , v[i] + f[i-k-1] )     con f[i] = 0 si i <= 0

Cada f[i] se calcula UNA sola vez y se guarda: O(n) en tiempo y memoria.

Ejecutar:  python paneles_prog_dinamica.py
"""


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


if __name__ == "__main__":
    v = [6, 7, 1, 30, 8, 2, 4]
    k = 2
    f, decision, elegidos = paneles_prog_dinamica(v, k)
    print("Ganancias:", v, "| k =", k)
    print("Ganancia maxima:", f[len(v)])
    print("Locales con panel:", elegidos)
    print(f"\n{'i':>3} {'v[i]':>6} {'f[i]':>6}   decision")
    for i in range(1, len(v) + 1):
        print(f"{i:>3} {v[i - 1]:>6} {f[i]:>6}   {'INSTALAR' if decision[i] else 'omitir'}")
