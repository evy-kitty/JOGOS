import random

def jogar():
    while True:  #Menu
        print("-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-")
        print("Escolha um dos temas para jogar forca,se diverta: ")
        print("I . COMIDA")
        print("II . OBJETOS")
        print("III . DISNEY")
        print("IV . SAIR")
        print("-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-")
        opcao = int(input("Digite a opção desejada: "))
    
        if opcao == 1:
            arquivo = open("comida.txt", "r")
            print("-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-")
            print("Tema escolhido : COMIDA.")

        elif opcao == 2:
            arquivo = open("objetos.txt", "r")
            print("-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-")
            print("Tema escolhido : OBJETOS.")

        elif opcao == 3:
            arquivo = open("disney.txt", "r")
            print("-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-")
            print("Tema escolhido : DISNEY.")

        elif opcao == 4:
            print(".-.-.-.-Saiu do jogo.-.-.-.")
            break 
        else:
            arquivo = open("comida.txt", "r")
            print("Ops...Opção inválida, Tema COMIDA escolhido automaticamente")

        palavras = []
        for linha in arquivo:
            palavras.append(linha.strip())
        palavra = random.choice(palavras)

        letras_acertadas = []
        for letra in palavra:
            letras_acertadas.append("_")

        def mostrar_letrar_acertadas(): 
            for letra in letras_acertadas: 
                print(letra, end=" ")

        acertou = False
        enforcou = False
        tentativa = 1
        erros = 0
        letras_erradas = []

        
        print("Tente adivinhar a palavra secreta: ")
        while(not acertou and not enforcou): 
            print("Letras que você já errou:", letras_erradas)
            mostrar_letrar_acertadas()
            print("")
            chute = input("Digite uma letra: ")
            indice = 0 
            if chute.upper() in palavra: 
                for letra in palavra: 
                    if chute.upper() == letra:
                        letras_acertadas[indice] = letra
                    indice = indice + 1
            else:
                if chute.upper() not in letras_erradas:
                    erros = erros + 1
                    letras_erradas.append(chute.upper())
                print("Erros:", erros)

            if erros == 6:
                print("Você perdeu :(\nA palavra era:", palavra)
                enforcou = True

            if letras_acertadas.count("_") == 0:
                mostrar_letrar_acertadas()
                print("")
                print("Parabéns, você acertou a palavra secreta!")
                acertou = True
            
            tentativa = tentativa + 1


if (__name__ == "__main__"):
    jogar()
