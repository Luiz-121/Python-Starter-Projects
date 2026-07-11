#importação de bibliotecas
import random as r
import pyfiglet
from colorama import Fore
#Definições
bem_vindo = pyfiglet.figlet_format("Bem-Vindo!", font="cricket")
resposta = ""
numerosDisponiveis = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
numeroCerto = r.choice(numerosDisponiveis)
reset = Fore.RESET
corErro = Fore.RED
corAcerto = Fore.GREEN
numeroTentado = None
#Menssagem inicial
print(bem_vindo)
#Entrada de dados
while resposta != "n" and numeroTentado != numeroCerto:
    numeroTentado = int(input("Informe um número aleatório (1 a 10): "))
    contagem = 0
    try:
#processamento de dados
            while numeroTentado != numeroCerto:
                if numeroTentado < 1 or numeroTentado > 10:
                    numeroTentado = int(input(corErro + "ERRO " + reset + "Informe um número aleatório " + Fore.YELLOW + "DE 1 A 10: " + reset))
                    contagem = 0
                if numeroTentado < numeroCerto:
                    numeroTentado = int(input("Muito baixo! Tente novamente: "))
                    contagem += 1
                if numeroTentado > numeroCerto:
                    numeroTentado = int(input("Muito alto! Tente novamente: "))
                    contagem += 1
#saída de dados
            while numeroTentado == numeroCerto:
                if contagem <= 1:
                    print(corAcerto + "PARABÉNS" + reset + f", você acertou com apenas 1 tentativa! O número certo era {numeroCerto}")
                    resposta = input("Deseja jogar de novo? (y/n): ")
                if contagem > 1:
                    print(f"Parabens você acertou o número em {contagem + 1} tentativas! O número sorteado era {numeroCerto}")
                    resposta = input("Deseja jogar de novo? (y/n): ")
                if resposta not in ("y", "n"):
                    print(corErro + "Erro: Coloque apenas as letras y ou n, para sim ou não" + reset)
                    resposta = input("Deseja jogar de novo? (y/n): ")
                if resposta == "n":
                    print(Fore.CYAN + "Obrigado por jogar, até a próxima!" + reset)
                    break
                if resposta == "y":
                    numeroCerto = r.choice(numerosDisponiveis)
                    numeroTentado = None
                    contagem = 0
    except ValueError:
        print(corErro + "Erro: Coloque números inteiros de 1 até 10!" + reset)