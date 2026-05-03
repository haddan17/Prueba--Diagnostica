'''2) Dado una cadena C, valide si C se encuentra en notación FEN (Forsyth-Edwards Notation), Forsyth
Edwards Notation. FEN (Wikipedia, 2025).'''
import re

def validar_fen(fen: str) -> bool:
    """
    Valida si una cadena cumple con la notacion FEN.
    Retorna True si es valida, False en caso contrario.
    """
    # Eliminar espacios al inicio/final y dividir
    partes = fen.strip().split()
    if len(partes) != 6:
        return False

    # 1. Colocacion de piezas
    piezas = partes[0]
    filas = piezas.split('/')
    if len(filas) != 8:
        return False

    for fila in filas:
        suma = 0
        for c in fila:
            if c.isdigit():
                suma += int(c)
            elif c in 'prnbqkPRNBQK':
                suma += 1
            else:
                return False  # caracter invalido
        if suma != 8:
            return False      # numero incorrecto de casillas en la fila

    # 2. Turno
    if partes[1] not in ('w', 'b'):
        return False

    # 3. Derechos de enroque
    enroque = partes[2]
    if enroque != '-':
        # Debe ser una combinacion de K, Q, k, q sin repetir
        if not all(c in 'KQkq' for c in enroque):
            return False
        if len(set(enroque)) != len(enroque):
            return False  # letras repetidas

    # 4. Casilla en passant
    ep = partes[3]
    if ep != '-':
        # Formato: letra a-h seguida de numero 1-6 (generalmente 3 o 6, pero validamos rango completo)
        if not re.fullmatch(r'[a-h][1-8]', ep):
            return False

    # 5. Reloj de medio movimiento
    try:
        medio = int(partes[4])
        if medio < 0:
            return False
    except ValueError:
        return False

    # 6. Numero de movimiento completo
    try:
        completo = int(partes[5])
        if completo < 1:
            return False
    except ValueError:
        return False

    # Si paso todas las pruebas
    return True


# Pruebas
if __name__ == '__main__':
    ejemplos = [
        "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1",  # posición inicial
        "rnbqkbnr/pppppppp/8/8/4P3/8/PPPP1PPP/RNBQKBNR b KQkq e3 0 1",
        "8/8/8/8/8/8/8/8 w - - 0 1",  # tablero vacio
        "invalid",                     # totalmente invalido
        "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w",  # faltan campos
        "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR x KQkq - 0 1",  # turno invalido
    ]

    for fen in ejemplos:
        resultado = "VALIDO" if validar_fen(fen) else "INVALIDO"
        print(f"{fen[:55]:55} -> {resultado}")