# Prueba Diagnóstica

**Valencia Haddan** 
**C.I:31.818.222** 
**7mo Semestre Seccion 1**

Este documento contiene una breve descripcion de los 3 ejercicios de la prueba, junto con las instrucciones de instalación de las dependencias y a su vez tiene el link de la defensa de dichos ejercicios resueltos en el cual se explica detalladamente cada ejercicio.

Defensa del video  https://youtu.be/C5uqQLXchVs

## 1. Requisitos y Dependencias

Los tres ejercicios están desarrollados en **Python**. Dado que hacen uso únicamente de la biblioteca estándar de Python  -(como el módulo `re` para expresiones regulares en el ejercicio 1 y 2), **no se requieren dependencias externas adicionales (paquetes de `pip`)**.

### Instalación de Python (Windows Package Manager - winget)

Si no tienes Python instalado en tu sistema Windows, puedes instalar la última versión abriendo **PowerShell** y ejecutando:

```powershell
winget install -e --id Python.Python.3.12
```

*(Nota: Alternativamente, puedes descargar el instalador oficial desde [python.org](https://www.python.org/downloads/) y asegurarte de marcar la opción "Add Python to PATH" durante la instalación).*

---

## Ejercicio 1: Clasificador de Expresiones Aritméticas

Este programa toma una cadena con una expresión aritmética y clasifica cada componente en categorías (NUMERO, OPERADOR, PAREN_IZQ, PAREN_DER, OPERANDO, ERROR).

1) Dado una cadena de expresión aritmética imprima cada componente según su clasificación 
( NUMERO, OPERADOR, PAREN_IZQ, PAREN_DER, OPERANDO, ERROR).
Reglas:
NUMERO: debe ser un entero o un real con el “.”,  como marcador de decimales, sin signo
OPERANDO: no debe tener espacios ni iniciar con un numero (VALOR, A, B, CONT)
OPERADOR: + - * /


## Ejercicio 2: Validador de Notación FEN (Ajedrez)

Este programa valida si una cadena de texto dada cumple correctamente con el estándar de notación FEN (Forsyth-Edwards Notation).

2) Dado una cadena C, valide si C se encuentra en notación FEN (Forsyth-Edwards Notation), Forsyth
Edwards Notation. FEN (Wikipedia, 2025).

## Ejercicio 3: Conjetura de Collatz

Este programa verifica el cumplimiento de la conjetura de Collatz en un intervalo de números enteros [p, q].

3) Escriba un código que verifique si se cumple la conjetura de collatz en enteros de un intervalo [p,q]. La 
conjetura indica que para cualquier número  entero positivo n se aplica:
Si n es par → n = n / 2,  Si n es impar  n = 3n + 1,
Ejemplo:  6 ≤ n  ≤ 8 

