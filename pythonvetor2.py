#2. Criar e coletar um vetor [100] inteiro e exibir:
#a. O maior e o menor valor;
#b. A média dos valores.

def main():
    a:int=0 
    maior:int=0
    media:int=0
    menor:int=0
    media:int=0 
    vetor: int = [0]*100
    for i in range(100):
        vetor[i] = int(input("Digite um valor inteiro: "))
        if vetor[i]>maior:
            maior=vetor[i]
    menor = vetor[0]
    for i in range(100):
        if vetor[i] < menor:
            menor = vetor[i]
    print ('menor ', menor)
    print('maior', maior)


    for i in range(100):
        media = media + vetor[i]
    media = media/100
    print('media ', media)


if __name__ == "__main__":
    main()