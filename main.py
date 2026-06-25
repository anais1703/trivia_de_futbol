import random
import pandas as pd

# Cargar archivo csv # es el paso 1
datos = pd.read_csv('preguntas_futbol_mejoradas.csv')
# print(datos.head(5))
# 2. Numero de jugadores
is_valid = False
while is_valid == False: # es el paso 3
    try:  
        numero_de_jugadores = int(input("Ingrese el numero de jugadores: ")) # es el paso 2
        if numero_de_jugadores > 0 and numero_de_jugadores <= 5: # es el el paso 4
            is_valid = True
        else:
            print(f"respuesta invalida, eliga un numero de 1 a 5")
    except ValueError: # es el paso 5
      print("respuesta invalida, eliga un numero de 1 a 5")
   
# Eleccion de 10 preguntas aleatorias sin repetir # paso 6
numero_de_preguntas_disponibles = len(datos) # paso 6
numero_de_preguntas_elegidas = random.sample(range(0, numero_de_preguntas_disponibles),10) # paso 6
puntaje = {} # paso 5
for i in range (1, numero_de_jugadores +1): # paso 5
    puntaje[f"jugador_{i}"] = 0  # paso 5

# Eleccion de jugador activo paso 5.1
jugador_activo = 1

for i in numero_de_preguntas_elegidas: # paso 7
    print(f"la pregunta es la numero: {numero_de_preguntas_elegidas.index(i)+1}") # paso 7
    print(" ") # paso 8
    print(datos.iloc[i]['pregunta']) # paso 7
    print(" ") # paso 7
    print(f"las opciones son: ")
    print(f"a.{datos.iloc[i]['opcion_a']}") # paso 7
    print(f" ") # paso 7
    print(f"b.{datos.iloc[i]['opcion_b']}") # paso 7
    print(f" ") # paso 7
    print(f"c.{datos.iloc[i]['opcion_c']}") # paso 7
    print(f" ") # paso 7
    print(f"d.{datos.iloc[i]['opcion_d']}") # paso 7
    print(f" ") # paso 7

    respuesta_correcta = datos.iloc[i]['respuesta_correcta'] # paso 7.1
    proxima_pregunta = False

    while proxima_pregunta ==False:
        is_valid = False # paso 9
        while is_valid == False: # paso 9
            respuesta = str(input("Seleccione entre la respuesta entre las opciones a, b, c, d: ")) # paso 8
            if respuesta in ['a', 'b', 'c', 'd']: # paso 9
                is_valid = True # paso 9
            else: # paso 9
                print("Respuesta no valida, intente de nuevo") # paso 9
        
        respuesta_del_usuario = datos.iloc[i][f'opcion_{respuesta}'] # paso 9.1
            
        if respuesta_del_usuario == respuesta_correcta: # paso 10
            puntaje[f"jugador_{jugador_activo}"] += 10 # paso 10.1
            print(f'Respuesta correcta, tu puntaje es: {puntaje}') # paso 10.1

            print(" ") # paso 10.1
            proxima_pregunta = True
        else:
            puntaje[f"jugador_{jugador_activo}"] -= 5 # paso 10.2
            print(f'Respuesta incorrecta, tu puntaje es: {puntaje}') # paso 10.2
            jugador_activo += 1 
            if jugador_activo >= numero_de_jugadores + 1:
                jugador_activo = 1
                proxima_pregunta = True
             
        
            print(" ")

    

    


    
        
    
             

        
    






