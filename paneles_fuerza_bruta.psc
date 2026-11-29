// Paneles publicitarios en una avenida - FUERZA BRUTA
// PanelesFB(v, i, k) = maxima ganancia usando solo los primeros i locales
// v[i] = ganancia del local i | k = locales vacios minimos entre paneles

Funcion r <- PanelesFB(v, i, k)
	Definir r, sinPanel, conPanel Como Entero
	Si i <= 0 Entonces
		r <- 0
	SiNo
		// Opcion 1: no instalar panel en el local i
		sinPanel <- PanelesFB(v, i - 1, k)
		// Opcion 2: instalar en el local i (los k locales anteriores quedan vacios)
		conPanel <- v[i] + PanelesFB(v, i - k - 1, k)
		Si conPanel > sinPanel Entonces
			r <- conPanel
		SiNo
			r <- sinPanel
		FinSi
	FinSi
FinFuncion

Algoritmo PanelesFuerzaBruta
	Definir n, k, i Como Entero
	Definir v Como Entero
	Repetir
		Escribir Sin Saltar "Cantidad de locales: "
		Leer n
	Hasta Que n >= 1
	Dimension v[n]
	Para i <- 1 Hasta n Hacer
		Escribir Sin Saltar "Ganancia del local ", i, ": "
		Leer v[i]
	FinPara
	Repetir
		Escribir Sin Saltar "k (locales vacios minimos entre paneles): "
		Leer k
	Hasta Que k >= 0
	Escribir "Ganancia maxima: ", PanelesFB(v, n, k)
FinAlgoritmo
