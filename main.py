num_ciclos = 0

dados_missao = [
    [22, 95, 90, 98, 85],
    [32, 80, 85, 85, 75],
    [25, 25, 15, 92, 80],
    [38, 50, 45, 88, 35],
    [28, 65, 55, 90, 60],
    [15, 85, 75, 96, 85],
    [24, 98, 95, 99, 90]
]

areas_monitoradas = [
 "Temperatura interna",
 "Comunicação com a base",
 "Sistema de energia",
 "Suporte de oxigênio",
 "Estabilidade operacional"
]

pontos_totais_ciclos = []
pontos_por_dados = [0, 0, 0, 0, 0]
pontos_ciclos = []
medias = [0, 0, 0, 0, 0]

# --- CORES DO TERMINAL ---
VERMELHO = '\033[91m'
VERDE = '\033[92m'
AMARELO = '\033[93m'
AZUL = '\033[94m'
RESET = '\033[0m'

def analisar_temperatura(temp):
    if temp < 18 or (temp > 30 and temp < 35):
        return 1, "Variação térmica detectada"
    elif temp > 35:
        return 2, "Temperatura muito elevada"
    return 0, "Temperatura ideal"

def analisar_comunicacao(comunicacao):
    if comunicacao < 30:
        return 2, "Perda severa de sinal"
    elif comunicacao >= 30 and comunicacao < 60:
        return 1, "Sinal instável"
    return 0, "Conexão perfeita"

def analisar_bateria(bateria):
    if bateria < 20:
        return 2, "Carga crítica"
    elif bateria >= 20 and bateria < 50:
        return 1, "Consumo elevado"
    return 0, "Energia estável"

def analisar_oxigenio(oxigenio):
    if oxigenio < 80:
        return 2, "Vazamento ou falha no suporte"
    elif oxigenio >= 80 and oxigenio < 90:
        return 1, "Níveis em queda"
    return 0, "Nível de oxigênio normal"

def analisar_estabilidade(estabilidade):
    if estabilidade < 40:
        return 2, "Risco iminente de falha estrutural"
    elif estabilidade >= 40 and estabilidade < 70:
        return 1, "Vibrações anormais"
    return 0, "Operação normal"

def analisar_tendencia(pontos_totais_ciclos):
    if pontos_totais_ciclos[0] < pontos_totais_ciclos[len(pontos_totais_ciclos) - 1]:
        print('A missão apresentou tendência de piora.')
    elif pontos_totais_ciclos[0] > pontos_totais_ciclos[len(pontos_totais_ciclos) - 1]:
        print('A missão apresentou tendência de melhora.')
    else:
        print('A missão permaneceu estável em relação ao início.')

def gerar_recomendacao(dados_do_ciclo):
    mensagens = []
    
    # Temperatura
    if dados_do_ciclo[0] < 18 or dados_do_ciclo[0] > 30:
        mensagens.append("Temperatura fora do padrão ideal.")
        
    # Comunicação
    if dados_do_ciclo[1] < 60:
        mensagens.append("Sinal de comunicação instável.")
        
    # Bateria
    if dados_do_ciclo[2] < 50:
        mensagens.append("Bateria abaixo do nível de segurança.")
        
    # Oxigênio
    if dados_do_ciclo[3] < 90:
        mensagens.append("Níveis de oxigênio em queda.")
        
    # Estabilidade
    if dados_do_ciclo[4] < 70:
        mensagens.append("Baixa estabilidade operacional.")

    if len(mensagens) >= 2:
        print("Recomendação: Entrar em modo de segurança ou abortar operações não essenciais.")
        
    elif len(mensagens) == 1:
        print(f"Recomendação: {mensagens[0]}")
    else:
        print("Recomendação: Todos os sistemas estáveis. Manter monitoramento atual.")


def status(pontos):
    status = f'{VERDE}NORMAL{RESET}'
    if pontos == 2:
        status = f'{VERMELHO}CRÍTICO{RESET}'
    elif pontos == 1:
        status = f'{AMARELO}ATENÇÃO{RESET}'
    return status


def status_missao(total_pontos):
    status = f'{VERDE}MISSÃO ESTÁVEL{RESET}'
    if total_pontos >= 3 and total_pontos <= 5:
        status = f'{AMARELO}MISSÃO EM ATENÇÃO{RESET}'
    elif total_pontos > 5:
        status = f'{VERMELHO}MISSÃO CRÍTICA{RESET}'
    return status

def gerar_conclusao(pontos_totais_ciclos, ciclos_criticos):
    ultimo_ciclo = pontos_totais_ciclos[-1]
    primeiro_ciclo = pontos_totais_ciclos[0]
    
    print('Conclusão:')
    if ciclos_criticos == 0 and ultimo_ciclo <= 5:
        print("A missão transcorreu com segurança e os sistemas mantiveram-se dentro das margens toleráveis. Operação bem-sucedida.")
        
    elif ultimo_ciclo < primeiro_ciclo and ciclos_criticos > 0:
        print("A missão apresentou instabilidade relevante durante a operação. Apesar da tentativa de recuperação no último ciclo, ainda existem sistemas em atenção e a equipe deve manter o plano de contingência ativo.")
    else:
        print("A missão operou sob alto risco e não apresentou recuperação suficiente no ciclo final. Protocolos de emergência máximos devem ser acionados imediatamente.")

print('='*80)
print('MISSION CONTROL AI')
print('='*80)
print('Missão: Xereta I')
print('Equipe: LunaCore')
print(f'Quantidades de ciclos analisados: {len(dados_missao)}')
print('='*80)

for ciclos in dados_missao:
    num_ciclos += 1
    print(f'{AZUL}Ciclo {num_ciclos}{RESET}')
    total_pontos = 0

    #temperatura
    pontos, obs = analisar_temperatura(ciclos[0])
    pontos_por_dados[0] += pontos
    total_pontos += pontos
    medias[0] += ciclos[0]
    print(f'{areas_monitoradas[0]}: {ciclos[0]} ºC | {status(pontos)} | {obs}')
    
    #comunicação
    pontos, obs = analisar_comunicacao(ciclos[1])
    pontos_por_dados[1] += pontos
    total_pontos += pontos
    medias[1] += ciclos[1]
    print(f'{areas_monitoradas[1]}: {ciclos[1]}% | {status(pontos)} | {obs}')

    #bateria
    pontos, obs = analisar_bateria(ciclos[2])
    pontos_por_dados[2] += pontos
    total_pontos += pontos
    medias[2] += ciclos[2]
    print(f'{areas_monitoradas[2]}: {ciclos[2]}% | {status(pontos)} | {obs}')

    #oxigenio
    pontos, obs = analisar_oxigenio(ciclos[3])
    pontos_por_dados[3] += pontos
    total_pontos += pontos
    medias[3] += ciclos[3]
    print(f'{areas_monitoradas[3]}: {ciclos[3]}% | {status(pontos)} | {obs}')

    #estabilidade
    pontos, obs = analisar_estabilidade(ciclos[4])
    pontos_por_dados[4] += pontos
    total_pontos += pontos
    medias[4] += ciclos[4]
    print(f'{areas_monitoradas[4]}: {ciclos[4]}% | {status(pontos)} | {obs}')
    
    pontos_totais_ciclos.append(total_pontos)
    print('')
    print(f'Pontuação de risco possível: {total_pontos}')
    print(f'Classificação do ciclo: {status_missao(total_pontos)}')

    gerar_recomendacao(ciclos)
    print('-'*80)

#=====================================================================================
print('='*80)
print('RELATÓRIO FINAL DA MISSÃO')
print('='*80)
print('Missão: Xereta I')
print('Equipe: LunaCore')
print(f'Quantidades de ciclos analisados: {len(dados_missao)}')
print('')
#=====================================================================================
for i in range(len(medias)):
    medias[i] = medias[i] / len(dados_missao)
    if i == 0:
        print(f'Médias de {areas_monitoradas[i]}: {medias[i]:.2f} ºC')
    else:
        print(f'Médias de {areas_monitoradas[i]}: {medias[i]:.2f}%')
print('')
#=====================================================================================
maior_pontuacao = pontos_totais_ciclos[0]
ciclo_maior_pontuacao = 0
media_pontuacao = 0
ciclos_criticos = 0

for i in range(len(pontos_totais_ciclos)):
    if pontos_totais_ciclos[i] > maior_pontuacao:
        maior_pontuacao = pontos_totais_ciclos[i]
        ciclo_maior_pontuacao = i
    media_pontuacao += pontos_totais_ciclos[i]

    if pontos_totais_ciclos[i] > 5:
        ciclos_criticos += 1

media_pontuacao = media_pontuacao / len(pontos_totais_ciclos)
print(f'Ciclo mais crítico: Ciclo {ciclo_maior_pontuacao + 1}')
print(f'Maior pontuação de risco: {maior_pontuacao}')
print(f'Risco médio da missão: {media_pontuacao:.2f}')
print(f'Quantidade de ciclos críticos: {ciclos_criticos}')
print('')
#=====================================================================================
print('Tendência da missão:')
analisar_tendencia(pontos_totais_ciclos)
print('')
print('Pontuação acumulada por área:')
maior = pontos_por_dados[0]
mais_afetada = 0 
for i in range(len(pontos_por_dados)):
    if i != 0 and pontos_por_dados[i] > maior:
        maior = pontos_por_dados[i]
        mais_afetada = i
    print(f'{areas_monitoradas[i]}: {pontos_por_dados[i]} pontos')
print('')
print('Área mais afetada:')
print(areas_monitoradas[mais_afetada])
print('')
#=====================================================================================
print('Classificação final da missão:')
print(status_missao(media_pontuacao))
print('')
gerar_conclusao(pontos_totais_ciclos, ciclos_criticos)
print('='*80)