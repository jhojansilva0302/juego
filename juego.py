# Importa listas y diccionarios de otro archivo llamado base_datos.py
# luchadores, cascos, pecheras, botas, capas, armas contienen datos de los objetos del juego
# personaje_jugador es un diccionario que guardará la selección del jugador
# jefe_maestro es un diccionario con información del jefe final
from base_datos import luchadores, cascos, pecheras, botas, capas, armas, personaje_jugador, jefe_maestro

# Importa el módulo random, usado para acciones aleatorias del jefe
import random  

# ----------------------
# Funciones de selección 
# ----------------------

# Función para seleccionar un luchador
def escoger_luchador():
    print("\n=== SELECCIÓN DE LUCHADOR ===")  # título de la selección
    for l in luchadores:  # Recorre la lista de luchadores
        print(f"{l['id']}. {l['nombre']} - {l['descripcion']}")  # Muestra cada luchador con id y descripción
    opcion = int(input("Elige un luchador: "))  # Pide al usuario que ingrese un número
    # Busca el luchador con el id seleccionado, o None si no existe
    elegido = next((l for l in luchadores if l["id"] == opcion), None)
    if elegido:  # Si encontró un luchador 
        # Guarda la información en personaje_jugador
        personaje_jugador["luchador"] = elegido["nombre"]
        personaje_jugador["descripcion"] = elegido["descripcion"]
        print(f"Has escogido a: {elegido['nombre']}")  # Muestra el luchador seleccionado
    else:
        print("Opción inválida.")  # Mensaje de error
        escoger_luchador()  # Llama de nuevo a la función para intentar otra vez

# Función genérica para seleccionar una prenda del personaje
def escoger_prenda(nombre, opciones, clave):
    print(f"\n=== SELECCIÓN DE {nombre.upper()} ===")  # Muestra título
    for i, item in enumerate(opciones, start=1):  # Recorre las opciones enumeradas
        print(f"{i}. {item}")  # Muestra cada prenda
    opcion = int(input(f"Elige {nombre.lower()}: "))  # Pide seleccionar opción
    if 1 <= opcion <= len(opciones):  # Si la opción es válida
        personaje_jugador[clave] = opciones[opcion - 1]  # Guarda la selección en el diccionario
        print(f"{nombre} seleccionado: {opciones[opcion - 1]}")  # Mensaje de confirmación
    else:
        print("Opción inválida.")  # Mensaje de error
        escoger_prenda(nombre, opciones, clave)  # Reintenta la selección

# Función para seleccionar un arma
def escoger_arma():
    print("\n=== SELECCIÓN DE ARMA ===")  # Muestra título
    for i, a in enumerate(armas, start=1):  # Muestra todas las armas enumeradas
        print(f"{i}. {a}")
    opcion = int(input("Elige un arma: "))  # Pide al jugador elegir
    if 1 <= opcion <= len(armas):  # Verifica que la opción sea válida
        personaje_jugador["arma"] = armas[opcion - 1]  # Guarda el arma seleccionada
        print(f"Arma seleccionada: {armas[opcion - 1]}")  # Confirma selección
    else:
        print("Opción inválida.")
        escoger_arma()  # Reintenta

# Función que muestra toda la información del personaje
def presentar_personaje():
    print("\n=== TU PERSONAJE FINAL ===")  # Título
    print(f"Luchador: {personaje_jugador['luchador']} - {personaje_jugador['descripcion']}")  # Muestra luchador
    print(f"Casco: {personaje_jugador['casco']}")  # Muestra casco
    print(f"Pechera: {personaje_jugador['pechera']}")  # Muestra pechera
    print(f"Botas: {personaje_jugador['botas']}")  # Muestra botas
    print(f"Capa: {personaje_jugador['capa']}")  # Muestra capa
    print(f"Arma: {personaje_jugador['arma']}")  # Muestra arma
    print("\n=== HISTORIA ===")  # Título historia
    # Genera una pequeña historia usando las selecciones del jugador
    print(f"En tierras lejanas, surge un {personaje_jugador['luchador'].lower()} "
          f"conocido por ser {personaje_jugador['descripcion'].lower()}.")
    print(f"Porta un {personaje_jugador['casco'].lower()} en su cabeza, "
          f"una {personaje_jugador['pechera'].lower()} que protege su torso, "
          f"y unas {personaje_jugador['botas'].lower()} que lo acompañan en cada paso.")
    print(f"Su {personaje_jugador['capa'].lower()} ondea al viento, mientras empuña "
          f"su {personaje_jugador['arma'].lower()}, listo para la batalla.")
    print("\n¡La leyenda de tu guerrero apenas comienza!")  # Mensaje final

# -----------------------------
# Vida y reducción por prendas
# -----------------------------

# Calcula vida extra según las prendas equipadas
def vida_extra_prendas():
    extra = 0  # Inicializa extra en 0
    if personaje_jugador["casco"] in ["Casco de hierro", "Casco vikingo"]:
        extra += 10  # Casco especial da +10 vida
    if personaje_jugador["pechera"] in ["Armadura pesada", "Armadura samurai"]:
        extra += 20  # Pechera especial da +20 vida
    if personaje_jugador["botas"] in ["Botas metálicas", "Botas ninja"]:
        extra += 5  # Botas especiales dan +5 vida
    if personaje_jugador["capa"] == "Capa mágica":
        extra += 15  # Capa mágica da +15 vida
    return extra  # Devuelve la vida extra

# Calcula reducción de daño según prendas equipadas
def reduccion_dano_prendas():
    reduccion = 0  # Inicializa reducción
    if personaje_jugador["casco"] in ["Casco de hierro", "Casco vikingo"]:
        reduccion += 2
    if personaje_jugador["pechera"] in ["Armadura pesada", "Armadura samurai"]:
        reduccion += 5
    if personaje_jugador["botas"] in ["Botas metálicas", "Botas ninja"]:
        reduccion += 1
    if personaje_jugador["capa"] == "Capa mágica":
        reduccion += 3
    return reduccion  # Devuelve reducción total

# Determina daño según arma seleccionada
def dano_arma():
    arma = personaje_jugador["arma"]  # Toma el arma del jugador
    if arma == "Katana":
        return 25
    elif arma == "Hacha de guerra":
        return 30
    elif arma == "Espada larga":
        return 20
    elif arma == "Lanza":
        return 15
    else:
        return 10  # Daño por arma básica

# -----------------------------
# Combate con jefe estratégico
# -----------------------------

def combate():
    vida_jugador = 100 + vida_extra_prendas()  # Vida inicial del jugador más bonus de prendas
    vida_jefe = jefe_maestro["vida"]  # Vida inicial del jefe
    pos_jugador = 0  # Posición inicial del jugador
    pos_jefe = jefe_maestro["posicion"]  # Posición inicial del jefe

    print(f"\n¡Ha aparecido {jefe_maestro['nombre']}! Prepárate para luchar.\n")

    while vida_jugador > 0 and vida_jefe > 0:  # Ciclo mientras ambos tengan vida
        print(f"\nVida jugador: {vida_jugador} | Vida jefe: {vida_jefe}")
        print(f"Posición jugador: {pos_jugador} | Posición jefe: {pos_jefe}")
        print("Acciones: [A] Atacar  [D] Mover Derecha  [I] Mover Izquierda  [S] Defender")
        
        accion = input("Elige tu acción: ").upper()  # Toma acción del jugador

        # Turno del jugador
        if accion == "A":  # Si ataca
            if abs(pos_jugador - pos_jefe) <= 1:  # Solo si está cerca
                daño = dano_arma()  # Calcula daño según arma
                print(f"¡Atacas al jefe con tu {personaje_jugador['arma']} causando {daño} de daño!")
                vida_jefe -= daño  # Resta vida al jefe
            else:
                print("Estás demasiado lejos para atacar.")
        elif accion == "D":  # Mover derecha
            pos_jugador += 1
            print("Te mueves a la derecha.")
            if pos_jefe > pos_jugador:
                pos_jefe -= 1  # Jefe retrocede si está más adelante
                print("El jefe retrocede.")
        elif accion == "I":  # Mover izquierda
            pos_jugador -= 1
            print("Te mueves a la izquierda.")
            if pos_jefe < pos_jugador:
                pos_jefe += 1  # Jefe avanza si está detrás
                print("El jefe avanza.")
        elif accion == "S":  # Defender
            print("Te preparas para defender el próximo ataque.")
        else:
            print("Acción inválida.")  # Si acción no es válida
            continue  # Salta al siguiente ciclo

        # Turno del jefe (estratégico)
        jefe_accion = random.choice(["A", "D", "I", "S"])  # Jefe actúa aleatoriamente
        if abs(pos_jugador - pos_jefe) <= 1 and jefe_accion == "A":  # Ataca solo si cerca
            arma_jefe = random.choice(jefe_maestro["armas"])  # Selecciona un arma aleatoria
            if arma_jefe == "Maza":
                daño_jefe = 20
            elif arma_jefe == "Espada oscura":
                daño_jefe = 25
            elif arma_jefe == "Lanza infernal":
                daño_jefe = 15
            else:
                daño_jefe = 10

            if accion == "S":  # Si jugador defendió
                daño_jefe //= 2  # Reduce daño a la mitad

            daño_jefe -= reduccion_dano_prendas()  # Reduce daño por prendas del jugador
            if daño_jefe < 0:
                daño_jefe = 0  # No puede ser negativo
            print(f"El jefe ataca con {arma_jefe} causando {daño_jefe} de daño.")
            vida_jugador -= daño_jefe  # Resta vida al jugador
        else:
            # Movimiento estratégico del jefe
            if pos_jefe < pos_jugador:
                pos_jefe += 1  # Avanza para acercarse
                print("El jefe avanza para acercarse.")
            elif pos_jefe > pos_jugador:
                pos_jefe -= 1  # Retrocede para mantener distancia
                print("El jefe retrocede para mantener distancia.")

    # Resultado final del combate
    if vida_jugador <= 0 and vida_jefe <= 0:
        print("\n¡Empate! Ambos caen en la batalla.")
    elif vida_jugador <= 0:
        print(f"\n¡Has sido derrotado por {jefe_maestro['nombre']}!")
    else:
        print(f"\n¡Felicidades! Has derrotado a {jefe_maestro['nombre']}!")

# -----------------------------
# Función principal
# -----------------------------
def main():
    print("=== BIENVENIDO AL JUEGO DE LUCHADORES ===")  # Mensaje de bienvenida
    escoger_luchador()  # Llama función para seleccionar luchador
    escoger_prenda("Casco", cascos, "casco")  # Selección de casco
    escoger_prenda("Pechera", pecheras, "pechera")  # Selección de pechera
    escoger_prenda("Botas", botas, "botas")  # Selección de botas
    escoger_prenda("Capa", capas, "capa")  # Selección de capa
    escoger_arma()  # Selección de arma
    presentar_personaje()  # Muestra resumen del personaje
    combate()  # Inicia combate con el jefe

# -----------------------------
# Punto de entrada
# -----------------------------
if __name__ == "__main__":  # Solo ejecuta main si este archivo se corre directamente
    main()
