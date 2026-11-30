def paneles_prog_dinamica(ganancias, locales_vacios_minimos):
    cantidad_locales = len(ganancias)

    mejor_ganancia = [0] * (cantidad_locales + 1)
    se_instala_panel = [False] * (cantidad_locales + 1)

    for local in range(1, cantidad_locales + 1):
        ganancia_sin_panel = mejor_ganancia[local - 1]
        local_compatible = max(local - locales_vacios_minimos - 1, 0)
        ganancia_con_panel = ganancias[local -
                                       1] + mejor_ganancia[local_compatible]
        if ganancia_con_panel > ganancia_sin_panel:
            mejor_ganancia[local] = ganancia_con_panel
            se_instala_panel[local] = True
        else:
            mejor_ganancia[local] = ganancia_sin_panel

    locales_con_panel = []
    local = cantidad_locales
    while local >= 1:
        if se_instala_panel[local]:
            locales_con_panel.append(local)
            local -= locales_vacios_minimos + 1
        else:
            local -= 1
    locales_con_panel.reverse()
    return mejor_ganancia, se_instala_panel, locales_con_panel


def leer_datos():
    while True:
        try:
            cantidad_locales = int(input("Numero de locales: "))
            if cantidad_locales >= 1:
                break
            print("Debe haber al menos 1 local.")
        except ValueError:
            print("Escribe un numero entero.")
    ganancias = []
    for numero_local in range(1, cantidad_locales + 1):
        while True:
            try:
                ganancias.append(
                    int(input(f"Ganancia del local {numero_local}: ")))
                break
            except ValueError:
                print("Escribe un numero entero.")
    while True:
        try:
            locales_vacios_minimos = int(
                input("k (locales vacios minimos entre paneles): "))
            if locales_vacios_minimos >= 0:
                return ganancias, locales_vacios_minimos
            print("k no puede ser negativo.")
        except ValueError:
            print("Escribe un numero entero.")


if __name__ == "__main__":
    ganancias, locales_vacios_minimos = leer_datos()
    mejor_ganancia, se_instala_panel, locales_con_panel = paneles_prog_dinamica(
        ganancias, locales_vacios_minimos)
    print("Ganancias:", ganancias, "| k =", locales_vacios_minimos)
    print("Ganancia maxima:", mejor_ganancia[len(ganancias)])
    print("Locales con panel:", locales_con_panel)
    print(f"\n{'local':>5} {'ganancia':>9} {'mejor':>6}   decision")
    for local in range(1, len(ganancias) + 1):
        accion = 'INSTALAR' if se_instala_panel[local] else 'omitir'
        print(
            f"{local:>5} {ganancias[local - 1]:>9} {mejor_ganancia[local]:>6}  {accion}")
