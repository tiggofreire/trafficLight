pontosCarteira=0
dividaDetran=0
veloVia=60
print("Em qual velocidade você está dirigindo?")
velocidade=int(input("Digite a velocidade: "))
multaVelocidade=140
if velocidade>veloVia*1.35:
    print(f"Você cometeu uma infração gravissima, sendo assim, ganhou 7 pontos na carteira e uma multa de 140 reais vezes 7, ou seja {140*7} reais")
    pontosCarteira+=7
    dividaDetran+=multaVelocidade*7
elif velocidade>veloVia*1.1:
    print(f"Você cometeu uma infração grave, sendo assim, ganhou 5 pontos na carteira e uma multa de 140 reais vezes 4 ou seja {140*4} reais")
    pontosCarteira+=5
    dividaDetran+=multaVelocidade*3
else: 
    print("Parabéns! Você respeitou o limite de velocidade.")   

print("Qual era a cor do semáforo?")
cor=input("Digite 1 para vermelho, 2 para amarelo e 3 para verde: ")
if cor== "1":
    print("Você parou no sinal?")
    parou=input("(S,s/N,n)")
    if parou== "N" or "n":
        print("Você recebeu 7 pontos em sua carteira e uma multa no valor de 300 reais")
        pontosCarteira+=7
        dividaDetran+=300
elif cor== "2" or "3":
    print("Não atravessou o sinal.")
else:
    print("Cor inválida.")

if pontosCarteira or dividaDetran >0:
    print(f"No fim do dia, você ficou com o valor de {dividaDetran} reais em multas e {pontosCarteira} em pontos na carteira")
else:
    print("Meus parabens! Você terminou o dia sem cometer nenhuma infração, continue sendo um bom condutor.")