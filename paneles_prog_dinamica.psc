// Paneles publicitarios en una avenida - PROGRAMACION DINAMICA (tabla bottom-up)
// f[i]        = maxima ganancia usando solo los primeros i locales
// decision[i] = 1 si en el local i se instala panel, 0 si se omite

Algoritmo PanelesPD
	Definir n, k, i, previo, sinPanel, conPanel Como Entero
	n <- 7
	k <- 2
	Dimension v[7], f[7], decision[7]
	v[1] <- 6
	v[2] <- 7
	v[3] <- 1
	v[4] <- 30
	v[5] <- 8
	v[6] <- 2
	v[7] <- 4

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
