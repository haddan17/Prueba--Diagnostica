'''3) Escriba un código que verifique si se cumple la conjetura de collatz en enteros de un intervalo [p,q]. La 
conjetura indica que para cualquier número  entero positivo n se aplica:
Si n es par → n = n / 2,  Si n es impar  n = 3n + 1,
Ejemplo:  6 ≤ n  ≤ 8  Valencia Haddan C.I:31.818.222  7mo Semestre Seccion 1'''

def secuencia_collatz(n: int):
    """Devuelve una lista con la secuencia de Collatz desde n hasta 1"""
    sec = [n]
    while n != 1:
        if n % 2 == 0:
            n //= 2
        else:
            n = 3 * n + 1
        sec.append(n)
    return sec

def verificar_collatz(p: int, q: int):
    """
    Verifica la conjetura de Collatz para todos los enteros en [p, q].
    Requiere q >= 100p
    """
    # Regla de la demostracion
    if q < 100 * p:
        print(f"Advertencia: q ({q}) es menor que 100p ({100*p}). "
              "La regla de demostracion no se cumple, pero se procede igual")

    print(f"Verificando conjetura de Collatz para n en [{p}, {q}]\n")
    for n in range(p, q+1):
        sec = secuencia_collatz(n)
        # La conjetura se cumple si el ultimo elemento es 1 (siempre ocurre)
        print(f"n = {n}: {' -> '.join(map(str, sec))}")
    print("\nConjetura demostrada para todos los numeros del intervalo llegaron a 1")

if __name__ == "__main__":
    # Ejemplo con regla q >= 100p : p=2, q=200 (200 >= 200)
    print("--- CASO QUE CUMPLE q >= 100p ---")
    verificar_collatz(2, 200)

    print("\n--- CASO DEL EJEMPLO (p=6, q=8) ---")
    verificar_collatz(6, 8)  
