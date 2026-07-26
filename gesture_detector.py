FINGER_LANDMARKS = [   
    (4, 3),    # thumb
    (8, 6),    # index
    (12, 10),  # middle
    (16, 14),  # ring
    (20, 18),  # pinky
]              # cada tupla ees (tip_id, mcp_id)
def get_fingers_up(landmarks):
    results = []
    for indice, (tip, mcp) in enumerate(FINGER_LANDMARKS):
        if indice == 0:
            results.append(landmarks.landmark[tip].x < landmarks.landmark[mcp].x)
        else:
            results.append(landmarks.landmark[tip].y < landmarks.landmark[mcp].y)
    return results
# Defino los gestos para cada accion con booleanos guardados en constantes
DRAW = [False, True, False, False, False]
MOVE = [False, True, True, False, False]
CLEAR = [True, True, True, True, True]
ERASE = [True, False, False, False, False]
CHANGE_COLOR = [False, False, False, False, True]
def detect_gesture(landmarks):
    comparison = get_fingers_up(landmarks)
    if comparison == DRAW:
        return "draw"
    elif comparison == MOVE:
        return "move"
    elif comparison == ERASE:
        return "erase"
    elif comparison == CHANGE_COLOR:
        return "change_color"
    elif comparison == CLEAR:
        return 'clear'
    else:
        return None