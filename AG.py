import random

# --- Definição do Problema da Mochila ---
# Lista de itens: tuplas (peso, valor)
ITENS = [
    (14, 72), (18, 95), (6, 30), (2, 15), (11, 60), (19, 98), (5, 42), (1, 18), (15, 75), (8, 48),
    (12, 66), (7, 35), (20, 100), (3, 22), (9, 50), (17, 88), (4, 25), (13, 68), (10, 55), (16, 85),
    (5, 38), (18, 92), (2, 12), (14, 70), (8, 45), (11, 58), (19, 94), (6, 32), (1, 15), (15, 78),
    (12, 62), (7, 40), (20, 99), (3, 20), (9, 48), (17, 85), (4, 28), (13, 65), (10, 52), (16, 82),
    (14, 75), (18, 90), (6, 28), (2, 10), (11, 62), (19, 96), (5, 40), (1, 20), (15, 80), (8, 42),
    (12, 68), (7, 38), (20, 95), (3, 25), (9, 52), (17, 90), (4, 30), (13, 70), (10, 58), (16, 88),
    (5, 35), (18, 88), (2, 18), (14, 78), (8, 50), (11, 55), (19, 92), (6, 35), (1, 12), (15, 72),
    (12, 64), (7, 42), (20, 98), (3, 18), (9, 45), (17, 82), (4, 22), (13, 60), (10, 50), (16, 80),
    (14, 70), (18, 96), (6, 25), (2, 14), (11, 65), (19, 90), (5, 45), (1, 16), (15, 82), (8, 40),
    (12, 60), (7, 30), (20, 92), (3, 24), (9, 55), (17, 86), (4, 26), (13, 72), (10, 60), (16, 84)
]
CAPACIDADE_MAXIMA = 500
TAMANHO_CROMOSSOMO = len(ITENS)

# Configurações do Algoritmo
TAMANHO_POPULACAO = 50
TAXA_MUTACAO = 0.05 # Aumentado levemente para evitar mínimos locais
GERACOES = 100

def criar_individuo():
    """Cria um indivíduo aleatório (lista de 0s e 1s)"""
    return [random.randint(0, 1) for _ in range(TAMANHO_CROMOSSOMO)]

def calcular_aptidao(individuo):
    """Calcula o valor da mochila. Se exceder o peso, a aptidão é 0."""
    peso_total = 0
    valor_total = 0
    
    for i in range(TAMANHO_CROMOSSOMO):
        if individuo[i] == 1:
            peso_total += ITENS[i][0]
            valor_total += ITENS[i][1]
            
    if peso_total > CAPACIDADE_MAXIMA:
        return 0  # Penalização severa: inviável
    return valor_total

def selecao_torneio(populacao):
    """Seleciona o melhor entre dois indivíduos escolhidos ao acaso"""
    competidores = random.sample(populacao, 2)
    return max(competidores, key=calcular_aptidao)

def cruzamento(pai1, pai2):
    """Troca metade dos genes entre os pais (Ponto Único)"""
    ponto = random.randint(1, TAMANHO_CROMOSSOMO - 1)
    filho1 = pai1[:ponto] + pai2[ponto:]
    filho2 = pai2[:ponto] + pai1[ponto:]
    return filho1, filho2

def mutacao(individuo):
    """Altera um bit aleatoriamente com base na taxa de mutação"""
    for i in range(TAMANHO_CROMOSSOMO):
        if random.random() < TAXA_MUTACAO:
            individuo[i] = 1 if individuo[i] == 0 else 0

# --- Execução Principal ---
print("Iniciando Algoritmo Genético para a Mochila...\n")
populacao = [criar_individuo() for _ in range(TAMANHO_POPULACAO)]

for geracao in range(GERACOES):
    # Avaliação e Ordenação
    populacao = sorted(populacao, key=calcular_aptidao, reverse=True)
    
    # Exibe o progresso a cada 10 gerações
    if geracao % 10 == 0:
        melhor_nota = calcular_aptidao(populacao[0])
        print(f"Geração {geracao}: Melhor Valor = {melhor_nota}")

    # Nova Geração
    nova_populacao = [populacao[0]] # Elitismo
    
    while len(nova_populacao) < TAMANHO_POPULACAO:
        pai1 = selecao_torneio(populacao)
        pai2 = selecao_torneio(populacao)
        f1, f2 = cruzamento(pai1, pai2)
        
        mutacao(f1)
        mutacao(f2)
        
        nova_populacao.extend([f1, f2])

    populacao = nova_populacao[:TAMANHO_POPULACAO]

# Resultado Final
melhor_solucao = populacao[0]
print("\n--- Resultado Final AG ---")
print(f"Melhor combinação (Cromossomo): {melhor_solucao}")
print(f"Valor Máximo Atingido: {calcular_aptidao(melhor_solucao)}")

peso_final = sum(ITENS[i][0] for i in range(TAMANHO_CROMOSSOMO) if melhor_solucao[i] == 1)
print(f"Peso Total Utilizado: {peso_final}/{CAPACIDADE_MAXIMA}")