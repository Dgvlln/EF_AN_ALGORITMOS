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
	Definir n, k Como Entero
	Dimension v[7]
	n <- 7
	k <- 2
	v[1] <- 6
	v[2] <- 7
	v[3] <- 1
	v[4] <- 30
	v[5] <- 8
	v[6] <- 2
	v[7] <- 4
	Escribir "Ganancia maxima: ", PanelesFB(v, n, k)
FinAlgoritmo
