#1. Criar e coletar um vetor [50] inteiro. Calcular e exibir:
#a. A média dos valores entre 10 e 200;
#b. A soma dos números ímpares.




def main():
    a:int=0
    b: int=0
    vetor: int=[0]*50
    for i in range(50):
        vetor[i] = int(input("Digite um valor inteiro: "))
        if (vetor[i] >=10) and (vetor[i] <=200):
             a = vetor[i]+a
        if vetor[i] %2 !=0:
            b= b+vetor[i]
    a = a/50

    print('media', a)
    print('soma dos impares ' , b)


if __name__ == "__main__":
    main()