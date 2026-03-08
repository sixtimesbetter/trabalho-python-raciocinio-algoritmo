print("bem-vindo ao calculo de suas notas (digite um numero de 0 a 10 se for superior sera corrigido") 
      
primeira = min(10, int(input("qual sua primeira nota?:")))

print()

segunda = min(10, int(input("qual sua segunda nota?:")))

print()

terceira = min(10, int(input("qual sua terceira nota?:")))

print()

quarta = min(10, int(input("qual sua quarta nota?:")))

print()

media = (primeira + segunda + terceira + quarta) / 4

print("com suas notas sua media ficou em:", media)