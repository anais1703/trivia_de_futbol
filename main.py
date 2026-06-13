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
   

# Eleccion de 10 preguntas aleatorias sin repetir
numero_de_preguntas_disponibles = len(datos)
numero_de_preguntas_elegidas = random.sample(range(0, numero_de_preguntas_disponibles),10)
puntaje = 0
for i in numero_de_preguntas_elegidas:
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
        
    if respuesta_del_usuario == respuesta_correcta:
        puntaje = puntaje + 10
        print(f'Respuesta correcta, tu puntaje es: {puntaje}')

        print(" ")
    else:
        puntaje = puntaje - 5
        print(f'Respuesta incorrecta, tu puntaje es: {puntaje}')

        print(" ")

    


    
        
    
             

        
    






