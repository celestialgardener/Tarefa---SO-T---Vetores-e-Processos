#fazem em python um processo que tenha uma função que retorne o nome da so.

# a mesma aplicação deve ter um procedimento que chama a saida
#da função de nome de so e dependendo da so faça a leitura da saida da função PING 
#e exiba APENAS a media de ping que é exibido na ultima linha do processo.

#usar split para que a saida seja o valor e milisegundos.
#(No Windows a saída deve ser Mdia = XXX ms e no Linux a saída deve ser avg separardo por /).

#processo de chamada de PING com 10 iterações em IPv4 para www.google.com.br 
#windows ping -4 -n 10 www.google.com.br
#Linux: ping -4 -c 10 www.google.com.br


"""LEMBRETE PESSOAL ESSE CODIGO DEMORA UM POUQUINHO PRA RODAR NAO FECHE ELE COM PRESSA ESPERA UNS 10 SEGUNDOS """




"""FUNCIONA NA MAQUINA VIRTUAL DE LINUX!!!!!! :D"""



import platform
import subprocess

def nome():
    system: str = '' #transforma o nome da so numa string
    system = platform.system() #pega o nome da so
    print(system)
    return system # rettorna 


def ping():
    so = nome()
    if so == "Windows":
        comando = ["ping", "-4", "-n", "10", "www.google.com.br"] 
    if so == "Linux":
        comando = ["ping", "-4", "-c", "10", "www.google.com.br"]
    
    resultado = subprocess.check_output(comando, universal_newlines=True) #o subprocess executa o comando e o checkoutput guarda o resultado, universal_newlines=True faz virar string em vez de bytes
    #se o stack nao mente posso trocar universal_newlines=True por text=True
    
    
    #print(resultado) #so precisa exibir a media do ping, entao cou comentar isso 

    linhas = resultado.split("\n") #corta as linhas com o \n 
        
    if so == "Windows":
            for linha in linhas:
                if "M,dia" in linha or "Average" in linha or "ms" in linha and "Resposta" not in linha: # o texto do output ta quebrado nao sei porque tem que usar outra letra pra achar
                    partes = linha.split("=") # partes = linha - (=)
                    media = partes[-1].strip() #partes[-1] pega o ultimo item do split e remove epsaços com o split()
                    print("Média do ping:", media)
    if so == "Linux":
            for linha in linhas:
                if "avg" in linha:
                    partes = linha.split("=")[1].strip().split("/")
                    media = partes[1]
                    print("Média do ping:", media, "ms")
     

def main():
    ping()


if __name__ == '__main__':
    main()