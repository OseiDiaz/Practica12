from Fibonacci import fibonacci, fibonacci_ascendente, fibonacci_descendente, fibonacci_recursivo
from time import time
import matplotlib.pyplot as plt

tiempo_asc = []
tiempo_des = []
tiempo_rec = []

for i in range(1, 41): 
    t0 = time()
    fibonacci_descendente(i)
    tiempo_des.append(round(time()-t0,6))

    t0 = time()
    fibonacci_ascendente(i)
    tiempo_asc.append(round(time()-t0,6))

datos = []
for i in range(1, 41):
    datos.append(1)

fig, ax = plt.subplots()
ax.plot(datos, tiempo_asc, label="fibonacci_descendente", marker="*", color="r")
ax.plot(datos, tiempo_asc, label="fibonacci:ascendente", marker="o", color="g")
ax.set_xlabel("Datos")
ax.set_ylabel("Tiempo")
ax.grid(True)
ax.legend(loc=2)

plt.title("Tiempos de ejecucion [s] fibonacci_descendente vs fibonacci_ascendente")
plt.show()