import random

# --- 1. As opções ---

racas = ['Humano', 'Elfo', 'Anão', 'Meio-orc', 'Gnomo', 'Orc']
classes = ['Guerreiro(a)', 'Mago(a)', 'Ladino(a)', 'Clérigo', 'Bárbaro(a)']

nomes_inicio = ["Zil", 'Gro', 'Bel', 'Tor', 'Fim']
nomes_fim = ['garr', 'dorn', 'fast', 'wick', 'bul']

print('\n ---- BEM VINDO(A) À FORJA DOS HERÓIS ----')
print('Estamos criando um novo aventureiro')

# --- 2. Fazer as escolhas (Random!) ---

raca_heroi = random.choice(racas)
classe_heroi = random.choice(classes)
nome_heroi = f'{random.choice(nomes_inicio)}{random.choice(nomes_fim)}'

# --- 3. Montar a ficha (Dicionário) ---

ficha_final = {
    'Nome': nome_heroi,
    'Raça': raca_heroi,
    'Classe': classe_heroi,
    # Rolando os status (3 a 18)
    'Força': random.randint(3, 18),
    'Inteligência': random.randint(3, 18),
    'Destreza': random.randint(3, 18),
    'Carisma': random.randint(3, 18)
}

# --- 4. Montar o Inventário ---

mochila_heroi = []

itens_iniciais = ['Poção de cura', 'Adaga enferrujada', 'Escudo de madeira',
                  'Maçã', 'Mapa antigo']

for i in range(3):
    item_escolhido = random.choice(itens_iniciais)
    mochila_heroi.append(item_escolhido)


print('\n --- FICHA PRONTA ---')
print(f'Nome: {ficha_final["Nome"]}')
print(f'Raça: {ficha_final["Raça"]}')
print(f'Classe: {ficha_final["Classe"]}')
print(' --- Status ---')
print(f'Força: {ficha_final["Força"]}')
print(f'Inteligência: {ficha_final["Inteligência"]}')
print(f'Destreza: {ficha_final["Destreza"]}')
print(f'Carisma: {ficha_final["Carisma"]}')
print(' --- INVENTÁRIO ---')
print(*mochila_heroi, sep=', ')
