import math
import random

# --- Definição do Problema da Mochila (100 Itens) ---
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
NUM_ITENS = len(ITENS)

def calcular_energia(estado):
    peso_total = 0
    valor_total = 0
    
    for i in range(NUM_ITENS):
        if estado[i] == 1:
            peso_total += ITENS[i][0]
            valor_total += ITENS[i][1]
            
    if peso_total > CAPACIDADE_MAXIMA:
        return 999999 # Penalização: Inválido
    
    return -valor_total # Negativo para minimizar a energia

def tempera_simulada(temp_inicial, taxa_resfriamento, temp_minima):
    # Estado inicial aleatório
    estado_atual = [random.randint(0, 1) for _ in range(NUM_ITENS)]
    energia_atual = calcular_energia(estado_atual)
    
    melhor_estado = list(estado_atual)
    melhor_energia = energia_atual
    
    temp = temp_inicial
    
    # Loop de resfriamento
    while temp > temp_minima:
        novo_estado = list(estado_atual)
        
        # Vizinhança: alterando 1 item aleatório
        idx_aleatorio = random.randint(0, NUM_ITENS - 1)
        novo_estado[idx_aleatorio] = 1 if novo_estado[idx_aleatorio] == 0 else 0
        
        nova_energia = calcular_energia(novo_estado)
        delta_e = nova_energia - energia_atual
        
        # Critério de Aceitação
        if delta_e < 0 or random.random() < math.exp(-delta_e / temp):
            estado_atual = list(novo_estado)
            energia_atual = nova_energia
            
            if energia_atual < melhor_energia:
                melhor_estado = list(estado_atual)
                melhor_energia = energia_atual
                
        temp *= taxa_resfriamento
        
    return melhor_estado, melhor_energia

# ==========================================
#      CONFIGURAÇÕES DO ALGORITMO
#      ALTERE OS VALORES APENAS AQUI!
# ==========================================

T_INICIAL = 1000
TAXA_RESF = 0.99
T_MINIMA = 0.1

# ==========================================
# EXECUÇÃO DO TESTE
# ==========================================
print(f"Iniciando Teste...")
print(f"Parâmetros: Temp Inicial = {T_INICIAL} | Taxa = {TAXA_RESF} | Temp Mínima = {T_MINIMA}\n")

estado_otimizado, menor_energia = tempera_simulada(T_INICIAL, TAXA_RESF, T_MINIMA)

# Resultados
valor_maximo = -menor_energia if menor_energia < 0 else 0
peso_final = sum(ITENS[i][0] for i in range(NUM_ITENS) if estado_otimizado[i] == 1)

print("--- Resultado Final TS ---")
print(f"Valor Máximo Atingido: {valor_maximo}")
print(f"Peso Total Utilizado: {peso_final}/{CAPACIDADE_MAXIMA}")