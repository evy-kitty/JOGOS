# Crie 3 temas diferentes para a forca, armazenando pelo menos 50 palavras de cada tema em 3 arquivos .txt separados. Exemplos de temas: animais, carros, jogos, escola, etc. (0,5 ponto)

# Crie um menu no início do jogo permitindo que o usuário escolha o tema que preferir. De acordo com o tema escolhido, abra o arquivo necessário e sorteie uma palavra para o jogo. (0,5 ponto)

# Corrija a lógica do enforcou, controlando somente a contagem de erros (quando o usuário erra a letra). (0,5 ponto)

# Crie um menu de jogos, permitindo que o usuário escolha jogar adivinhação ou forca, de modo que o jogo funcione em laço infinito, parando somente se o usuário digitar a opção de sair do jogo. (1,0 ponto)

# Valor total: 2,5 pontos
# Data de entrega: 17/04/2025


import adivinhacao
import forca
while True:
    print(".-.-.-.-MENU DE JOGOS.-.-.-.-")
    print("I . ADIVINHAÇÃO")
    print("II . FORCA")
    print("III . SAIR")
    opcao = int(input("Digite a opção desejada:"))

    if opcao == 1:
        adivinhacao.jogar()
    elif opcao == 2:
        forca.jogar()
    elif opcao == 3:
        break
    else:
        print("Ops...Opção inválida")
        print("entrara em Adivinhação automaticamente")
        adivinhacao.jogar()
        