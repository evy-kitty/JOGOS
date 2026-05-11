import random

def jogar():
    while True:
        print("Bem vindo Grande Detetive, selecione uma opção abaixo:")
        print("I . SIMPLES . número de 0 a 25")
        print("II . INTERMEDIARIO . número de 0 a 50 ")
        print("III . COMPLEXO . número de 0 a 100")
        print("IV . SAIR")
        print("-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.")
        op = int(input("Digite a opção desejada: "))
    
        if op == 1:
            sort_m = 25
            tent_m = 3
            print("-.-.-.-.-.-.-.-.-.-.-.-..-.-.-.-.-.-.-")
            print("I . nível Simples detetive, você tem 3 tentativas.")




        elif op == 2:
            sort_m = 50
            tent_m = 5
            print("-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.")
            print("II . nível Intermediario detetive, você tem 5 tentativas.")




        elif op == 3:
            sort_m = 100
            tent_m = 10
            print("-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.")
            print("III . nível Complexo detetive, você tem 10 tentativas.")




        elif op == 4:
            print(".-.-.-SAIU DO JOGO.-.-.-")
            break 
        else:
            sort_m = 100
            tent_m = 10
            print("-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.")
            print("Ops... opção invalida")
    

        errou = True
        tent = 1
        numero = random.randint(0,sort_m)
        while (tent <= tent_m):
            print("Tentativa:", tent)
            chute = int(input(f'Vamos ver se você tem mente de detetive: que número eu escolhi? :'))
            if chute == numero:
                print("Olha de primeira voce e um grande detetive!")
                errou = False
                break
            else:
                if chute > numero :
                    print("Ainda não e isso tente um menor :3")
                else:
                    print("Ainda não e isso tente um maior :3")

            tent = tent + 1
                
        if errou == True:
            print("Foi uma pena, o número que eu escolhi era:", numero)
            print(".-.-.-FIM DO JOGO.-.-.-")
 
if (__name__ == "__main__"):
    jogar()       