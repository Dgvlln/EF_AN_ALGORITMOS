// Paneles publicitarios en una avenida - PROGRAMACION DINAMICA (tabla bottom-up)
// f[i]        = maxima ganancia usando solo los primeros i locales
// decision[i] = 1 si en el local i se instala panel, 0 si se omite

Algoritmo PanelesPD
	Definir n, k, i, previo, sinPanel, conPanel Como Entero
	Definir v, f, decision Como Entero
	Repetir
		Escribir Sin Saltar "Cantidad de locales: "
		Leer n
	Hasta Que n >= 1
	Dimension v[n], f[n], decision[n]
	Para i <- 1 Hasta n Hacer
		Escribir Sin Saltar "Ganancia del local ", i, ": "
		Leer v[i]
	FinPara
	Repetir
		Escribir Sin Saltar "k (locales vacios minimos entre paneles): "
		Leer k
	Hasta Que k >= 0

	// Caso base: con un solo local conviene instalar el panel
	f[1] <- v[1]
	decision[1] <- 1

	Para i <- 2 Hasta n Hacer
		sinPanel <- f[i - 1]
		previo <- i - k - 1
		Si previo >= 1 Entonces
			conPanel <- v[i] + f[previo]
		SiNo
			conPanel <- v[i]
		FinSi
		Si conPanel > sinPanel Entonces
			f[i] <- conPanel
			decision[i] <- 1
		SiNo
			f[i] <- sinPanel
			decision[i] <- 0
		FinSi
	FinPara
	Escribir "Ganancia maxima: ", f[n]

	// Reconstruccion de los locales elegidos (de derecha a izquierda)
	i <- n
	Mientras i >= 1 Hacer
		Si decision[i] = 1 Entonces
			Escribir "Instalar panel en el local ", i
			i <- i - k - 1
		SiNo
			i <- i - 1
		FinSi
	FinMientras
FinAlgoritmo
