
'''1) Dado una cadena de expresión aritmética imprima cada componente según su clasificación 
( NUMERO, OPERADOR, PAREN_IZQ, PAREN_DER, OPERANDO, ERROR).
Reglas:
NUMERO: debe ser un entero o un real con el “.”,  como marcador de decimales, sin signo
OPERANDO: no debe tener espacios ni iniciar con un numero (VALOR, A, B, CONT)
OPERADOR: + - * /  Valencia Haddan C.I:31.818.222 7mo Semestre Seccion 1'''
import re
def clasificar_expresion(expresion):
    tokens= []
    i = 0
    n = len (expresion)
    balance = 0
    error_balance = False

    while i < n:
        ch = expresion[i]
        #Ignorar espacios

        if ch.isspace():
            i += 1
            continue 

        # Numero entero o real
        if ch.isdigit() or ch == '.':
            inicio = i
            while i < n and (expresion[i].isdigit() or expresion[i] == '.'):
                i += 1
            token_str = expresion[inicio:i]
            # Validar formato número
            if re.match(r'^\d+(\.\d+)?$', token_str):
                tokens.append(('NUMERO', token_str))
            else:
                tokens.append(('ERROR', token_str))
            continue

        # Paréntesis izquierdo
        if ch == '(':
            tokens.append(('PAREN_IZQ', ch))
            balance += 1
            i += 1
            continue

        # Paréntesis derecho
        if ch == ')':
            tokens.append(('PAREN_DER', ch))
            balance -= 1
            if balance < 0:
                error_balance = True
            i += 1
            continue

        # Operador
        if ch in '+-*/':
            tokens.append(('OPERADOR', ch))
            i += 1
            continue

        # Operando (identificador)
        if ch.isalpha():
            inicio = i
            while i < n and (expresion[i].isalnum() or expresion[i] == '_'):
                i += 1
            token_str = expresion[inicio:i]
            tokens.append(('OPERANDO', token_str))
            continue

        # Cualquier otro carácter: error
        tokens.append(('ERROR', ch))
        i += 1

    # Mensaje de balance de paréntesis
    if not error_balance and balance == 0:
        mensaje = "PARENTESIS BALANCEADOS."
    else:
        mensaje = "PARENTESIS NO BALANCEADOS."

    # Construir salida
    salida = ' '.join(f"{tipo} {valor}" for tipo, valor in tokens)
    print(salida)
    print(mensaje)

# Ejemplo de uso
if __name__ == "__main__":
    entrada = input("Ingrese la expresión: ")
    clasificar_expresion(entrada)
