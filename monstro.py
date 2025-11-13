import random

tipos_monstros = ['Goblin', 'Esqueleto', 'Lobo Gigante', 'Slime']

locais_encontro = ['Caverna escura', 'Floresta assombrada', 'Riacho', 'Ruína']

monstros = {
    'tipo': random.choice(tipos_monstros),
    'local': random.choice(locais_encontro),
    'vida': random.randint(10, 50),
    'ataque': random.randint(1, 8)
}

print('\n Ficha do monstro')
print('Tipo:', monstros['tipo'])
print('Local:', monstros['local'])
print('Vida:', monstros['vida'])
print('Ataque:', monstros['ataque'])
