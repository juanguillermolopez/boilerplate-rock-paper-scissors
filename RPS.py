# The example function below keeps track of the opponent's history and plays whatever the opponent played two plays ago. It is not a very good player so you will need to change the code to pass the challenge.

def player(prev_play, opponent_history=[]):
    # Si no hay jugada previa, inicializar
    if prev_play == "":
        opponent_history.clear()
        return "R"

    opponent_history.append(prev_play)

    # Estrategia contra quincy (patrón fijo: R, R, P, P, S)
    if len(opponent_history) > 4:
        # Verificar si sigue el patrón de quincy
        quincy_pattern = ["R", "R", "P", "P", "S"]
        is_quincy = True
        for i in range(min(5, len(opponent_history))):
            if opponent_history[-(i + 1)] != quincy_pattern[-(i + 1) % 5]:
                is_quincy = False
                break

        if is_quincy:
            # Predecir el próximo movimiento de quincy
            next_quincy_move = quincy_pattern[len(opponent_history) % 5]
            # Jugar lo que vence a su próximo movimiento
            if next_quincy_move == "R":
                return "P"
            elif next_quincy_move == "P":
                return "S"
            else:
                return "R"

    # Estrategia contra kris (juega lo contrario a mi último movimiento)
    # Como no tengo mi historial, necesito inferirlo
    if len(opponent_history) > 1:
        # Si kris siempre juega para vencer mi movimiento anterior
        # Podemos inferir mi movimiento anterior basado en lo que jugó kris
        # Si kris jugó X, entonces yo jugué lo que X vence
        last_kris_move = opponent_history[-1]
        if last_kris_move == "R":  # R vence a S, entonces yo jugué S
            my_last_move = "S"
        elif last_kris_move == "P":  # P vence a R, entonces yo jugué R
            my_last_move = "R"
        else:  # S vence a P, entonces yo jugué P
            my_last_move = "P"

        # Kris jugará para vencer mi último movimiento
        # Si yo jugué X, kris jugará lo que vence a X
        if my_last_move == "R":
            kris_next = "P"
        elif my_last_move == "P":
            kris_next = "S"
        else:
            kris_next = "R"

        # Jugar lo que vence a lo que probablemente jugará kris
        if kris_next == "R":
            return "P"
        elif kris_next == "P":
            return "S"
        else:
            return "R"

    # Estrategia contra mrugesh (usa mi movimiento más frecuente)
    # Necesito ser impredecible, usar una estrategia aleatoria pero con tendencia
    # a contrarrestar lo que probablemente espere mrugesh

    # Estrategia contra abbey (basada en patrones)
    # Analizar los últimos movimientos para detectar patrones

    # Por defecto, usar una estrategia basada en el historial
    if len(opponent_history) > 2:
        # Analizar los últimos movimientos del oponente
        last_two = "".join(opponent_history[-2:])

        # Buscar patrones simples
        if last_two == "RR":
            return "P"
        elif last_two == "RP":
            return "S"
        elif last_two == "RS":
            return "R"
        elif last_two == "PR":
            return "P"
        elif last_two == "PP":
            return "S"
        elif last_two == "PS":
            return "R"
        elif last_two == "SR":
            return "P"
        elif last_two == "SP":
            return "S"
        elif last_two == "SS":
            return "R"

    # Si no hay suficiente historial, jugar aleatoriamente
    # con una ligera tendencia a contrarrestar lo más común
    if len(opponent_history) > 0:
        # Contar frecuencias de movimientos
        count_r = opponent_history.count("R")
        count_p = opponent_history.count("P")
        count_s = opponent_history.count("S")

        # Predecir que jugará lo más frecuente
        if count_r >= count_p and count_r >= count_s:
            return "P"  # Papel vence a piedra
        elif count_p >= count_r and count_p >= count_s:
            return "S"  # Tijeras vence a papel
        else:
            return "R"  # Piedra vence a tijeras

    # Por defecto, jugar piedra
    return "R"