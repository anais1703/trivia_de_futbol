import random
import pandas as pd

# Cargar archivo csv
datos = pd.read_csv('preguntas_futbol_100.csv')
# print(datos.head(5))

# Numero de jugadores
is_valid = False
while is_valid == False:
    try:  
        numero_de_jugadores = int(input("Ingrese el numero de jugadores: "))
        if numero_de_jugadores > 0 and numero_de_jugadores <= 5:
            is_valid = True
        else:
            print(f"respuesta invalida, eliga un numero de 1 a 5")
    except ValueError:
      print("respuesta invalida, eliga un numero de 1 a 5")

# crear una lista con los puntajes de los jugadores
puntajes = [0] * numero_de_jugadores

# Eleccion de 10 preguntas aleatorias} * sin repetir
numero_de_preguntas_disponibles = len(datos)
numero_de_preguntas_elegidas = random.sample(range(0, numero_de_preguntas_disponibles),10)
numero_del_jugador_activo = 1
for i in numero_de_preguntas_elegidas:
    print(f"es el turno del jugador {numero_del_jugador_activo}")
    print(f"la pregunta es la numero: {numero_de_preguntas_elegidas.index(i)+1}")
    print(" ")
    print(datos.iloc[i]['pregunta'])
    print(" ")
    print(f"las opciones son: ")
    print(f"a.{datos.iloc[i]['opcion_a']}")
    print(f" ") 
    print(f"b.{datos.iloc[i]['opcion_b']}")
    print(f" ")
    print(f"c.{datos.iloc[i]['opcion_c']}")
    print(f" ")
    print(f"d.{datos.iloc[i]['opcion_d']}")
    print(f" ")

    respuesta_correcta = datos.iloc[i]['respuesta_correcta']

    is_valid = False
    while is_valid == False:
         respuesta = str(input("Seleccione entre la respuesta entre las opciones a, b, c, d: "))
         if respuesta in ['a', 'b', 'c', 'd']:
             is_valid = True
         else:
             print("Respuesta no valida, intente de nuevo")
    
    respuesta_del_usuario = datos.iloc[i][f'opcion_{respuesta}']
    is_correct = False
    pasaron_todos_los_jugadores = False
    jugadores_contados = 1
    while is_correct == False or pasaron_todos_los_jugadores == False:


        if respuesta_del_usuario == respuesta_correcta:
            puntajes[numero_del_jugador_activo-1] += 10
            print(f'Respuesta correcta, tu puntaje es: {puntajes[numero_del_jugador_activo-1]}')
            is_correct = True
            pasaron_todos_los_jugadores = True


            print(" ")
        else:
             
            if jugadores_contados <= numero_de_jugadores:
                puntajes[numero_del_jugador_activo-1] -= 5
                print(f"Respuesta incorrecta, tu puntaje es: {puntajes[numero_del_jugador_activo-1]}")
                jugadores_contados +=1
                numero_del_jugador_activo +=1
                if numero_del_jugador_activo <= numero_de_jugadores:
                    print(f"es el turno del jugador {numero_del_jugador_activo}")
                    is_valid = False

                    while is_valid == False:
                        respuesta = str(input("Seleccione entre la respuesta entre las opciones a, b, c, d: "))
                        if respuesta in ['a', 'b', 'c', 'd']:
                            is_valid = True
                        else:
                            print("Respuesta no valida, intente de nuevo")

                    respuesta_del_usuario = datos.iloc[i][f'opcion_{respuesta}']
                    print(respuesta_del_usuario)
                    print(" ")
            
            else:
                pasaron_todos_los_jugadores = True
                numero_del_jugador_activo = 1
                jugadores_contados = 1
                is_correct = True
                print(F"avanzamos a la siguiente pregunta")


    


    
        
    
             

        
    






