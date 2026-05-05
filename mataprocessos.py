#2. Fazer em Python uma aplicação que liste os processos ativos, permita ao usuário entrar com o
#nome ou o PID do processo e o mate.

#A aplicação deverá funcionar, minimamente em Windows e Linux.
#É notório que cada SO tem comandos diferentes para as ações supracitadas, portanto:
#A main deve possibilitar o usuário a entrar com 4 valores (1 – para listar os processos, 2 – para
#matar por PID, 3 – para matar por nome e 9 – para encerrar a aplicação)

#1) deve haver uma função chamada os, que identifica e retorna o nome do Sistema Operacional

#2) Deve haver um procedimento que permita chamar processos filhos e executá-los, de acordo
#com o SO.
#Depois de escolher a opção, se for a opção 1, já deve-se exibir os processos ativos, senão, se for
#a opção 2, na main deve-se pedir o PID do processo a se matar e passar como parâmetro para a
#função que chama processo filho, senão, se for a opção 3, na main deve-se pedir o nome do
#processo a se matar e passar como parâmetro para a função que chama processo filho.
#Dicas:
#1) Chamada de processo para listagem da tabela de processos:
#Windows: TASKLIST /FO TABLE
#Linux: ps -ef
#2) Chamada de processo que mata processo por PID:
#Windows: TASKKILL /PID pid_do_processo
#Linux: kill -9 pid_do_processo
#3) Chamada de processo que mata processo por Nome:
#Windows: TASKKILL /IM nome_do_processo
#Linux: pkill -f nome_do_processo

import platform
import subprocess

def os():
    system: str = '' #transforma o nome da so numa string
    system = platform.system() #pega o nome da so
    print(system)
    return system # rettorna 

def executor(comando):
    resultado = subprocess.run( #roda o comando na terminal 
            comando, 
            capture_output=True, #captura a saida
            text=True, #igual no outro arquivo, faz bytes virarem strings
            encoding="cp850"  # importante para Windows #corrige acentos, tipo naquele ultimo codigo, mas estava funcionando entao nao vou mecher
        )
    print(resultado.stdout)





def main():
    so = os()
    escolha:int =0 

    print("1 - Listar processos")
    print("2 - matar por PID")
    print("3 - matar por nome")
    print("9 - Sair")

    escolha = int(input("escolhe ai"))
    if escolha == 1: #lista processos 
        if so == "Windows":
                comando = ["TASKLIST", "/FO", "TABLE"]
        if so == "Linux":
                comando = ["ps", "-ef"]
        executor(comando)
    if escolha == 2: #mata por pid
         pid = input("Digite o PID: ")

         if so == "Windows":
                comando = ["TASKKILL", "/PID", pid]
         if so == "Linux":
                comando = ["kill", "-9", pid]
         executor(comando)
    if escolha == 3: #mata por nome 
         nome = input("Digite o nome do processo: ")

         if so == "Windows":
                comando = ["TASKKILL", "/IM", nome]
         if so == "Linux":
                comando = ["pkill", "-f", nome]
         executor(comando)
    if escolha == 9: #chega
          print("bye bye")
         


if __name__=="__main__":
    main()