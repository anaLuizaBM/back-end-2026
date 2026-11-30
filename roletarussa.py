import random
import os 
import sys 
import time
import webbrowser


def sortear():
    opcoes = 6 
    escolha = random.randint( 1, opcoes)

    try:
        entrada = int(input(f"Escolha um número entre 1 e {opcoes}"))
        if entrada < 1 or entrada > opcoes:
            raise ValueError("Número fora do intervalo!")
        
    except ValueError as e: 
        print(f"Entrada invalida: {e}. Tente Novamente!")

    if entrada == escolha:

        if sys.platform == 'win32':
            print("Seu PC seá desligado! apenas chore!😂")
            time.sleep(3)
            os.system("shutdown /s /t 1")
        elif sys.plataform == 'linux' or sys.plataform  == 'linux2':
            os.system("shutdown now")
        elif sys.plataform == 'darwin':
            os.system("shutdown -h now")

    else: 
        print("Você esta seguro, por enquanto🤞")
            
sortear()