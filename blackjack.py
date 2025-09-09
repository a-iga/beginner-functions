import random
# não pode passar de 21
# a pessoa precisa ter a opção de parar
variavel_cartas = 0
quer_continuar = True
while variavel_cartas <= 21 and quer_continuar == True:
    carta_nova = random.randint(1, 10)
    variavel_cartas += carta_nova
    print(variavel_cartas)
    decisao = input('Quer continuar? S/N')
    if decisao == 'S':
        continue
    elif decisao == 'N':
        quer_continuar = False
        print(f'Fim de jogo! A sua mão é: {variavel_cartas}')
mao_banca = random.randint(1, 21)
print(f'A mão da banca é: {mao_banca}')
if variavel_cartas > 21:
    print('Você perdeu!')
elif variavel_cartas <= 21 and mao_banca < variavel_cartas:
    print('Você ganhou!')