import random
print(f" Juego de Piedra vs Papel vs Tijera ")
print("---------------")

jugador=(input("Ingresa tu nombre: "))

puntos_jugador = 0
puntos_random = 0

posibilidades =["piedra", "papel", "tijera"]


while True:
    persona =input("\nEscoja entre piedra, papel o tijera (o escriba 'finalizar' para terminar el juego): ")
    if persona =="finalizar":
        break
    
    if persona not in posibilidades:
        print("opcion invalida, ingresa la correcta ")
        continue
     
    print("-----------------------")
    maquina=random.choice(posibilidades)
    print(f"la maquina eligio {maquina}")
    
    if persona == maquina: 
        print("empate")
    elif (persona == "piedra" and maquina == "tijera") or \
         (persona =="papel" and maquina == "piedra") or \
         (persona =="tijera" and maquina == "papel"):
        print(f"felicidades {jugador}, obtuviste la victoria")
        puntos_jugador +=1
    else:
        print("perdiste, la maquina se lleva la victoria")
        puntos_random +=1
        
    
    print(f"\n Marcador final: {jugador} {puntos_jugador} , maquina {puntos_random} ")
    
    
    
print("\n juego terminado")
print(f"\n puntucion final {jugador} {puntos_jugador}, Maquina {puntos_random}")
    

if puntos_jugador > puntos_random:
        print(f"{jugador} ganaste mas puntos que la maquina ")
elif puntos_jugador < puntos_random:
        print(f"La maquina optuvo mas puntos")
else:
    print(f"ambos quedaron empatados ")
    


    
    
    
        
        
    
    
    

