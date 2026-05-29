#jogo de advinhacao, utilizando "Random" (primeiro contato)
import random
Nsorteado = random.randint(1,10)
print("--- Voce tem 5 tentativas para acertar o numero sorteado ---\n")
tentativa = 5
while tentativa > 0 and tentativa <= 5 :
     NumU = int(input("Digite seu numero:\n"))
     tentativa = tentativa - 1
     if NumU == Nsorteado :
      print("Voce Acertou, Parabens\n")
      break
     print("voce ainda tem %d tentativas: \n" %tentativa)
     if tentativa == 0 :
      print("Voce esgotou as tentativas, Perdeu!\n O numero do dia e %d" %Nsorteado)
      break
     if NumU < Nsorteado :
      print("Muito Baixo\n")
     elif NumU > Nsorteado :
      print("Muito Alto\n")
   