# #Ejercicio 1:
# ##La Sucesión de Lucas
# La sucesión de Lucas es una serie infinita similar a Fibonacci, definida por:
# * L(n) = L(n-1) + L(n-2)
# con valores iniciales
# * L(0) = 2 y L(1) = 1
# Generando la secuencia 2, 1, 3, 4, 7, 11, 18, 29, 47, ...

def lucas(n):
    if n == 0:
        return 2
    elif n == 1:
        return 1
    else:
        return lucas(n-1) + lucas(n-2)

if __name__ == "__main__":
    n = 0
    print(f"El {n}-ésimo número de Lucas es: {lucas(n)}")