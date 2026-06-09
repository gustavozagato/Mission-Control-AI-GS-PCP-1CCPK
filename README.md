# Mission Control AI - Missão Xereta I

Este projeto é a entrega da Global Solution (GS2026.1) da disciplina de Pensamento Computacional e Automação com Python. Trata-se de um sistema em Python capaz de simular o monitoramento inteligente de uma missão espacial experimental, analisando dados críticos e gerando alertas automáticos.

## Equipe LunaCore (Turma 1CCPK)
Gustavo Zagato Bottechia - RM: 569420  
Davi Q. Zuolo - RM: 571669  
Daniel Vilela Mana - RM: 571632  

**Link do Vídeo Pitch:** https://youtu.be/6ybU6BVKWto

---

## Sobre o Projeto
Na indústria aeroespacial, a tomada de decisão rápida e baseada em dados é essencial para a sobrevivência da tripulação e sucesso da missão. O **Mission Control AI** atua como o "cérebro" de monitoramento da missão *Xereta I*. 

O sistema processa uma matriz de dados simulados contendo múltiplos ciclos operacionais, monitorando 5 grandezas físicas vitais:
1. Temperatura interna (ºC)
2. Comunicação com a base (%)
3. Sistema de energia / Bateria (%)
4. Suporte de oxigênio (%)
5. Estabilidade operacional (%)

## Funcionalidades e Inteligência do Sistema
O código foi estruturado utilizando boas práticas de programação (como funções parametrizadas e tuplas) e não requer bibliotecas externas. Suas principais funções incluem:
* **Análise de Risco em Tempo Real:** Avalia cada parâmetro e o classifica visualmente no terminal como `NORMAL` (Verde), `ATENÇÃO` (Amarelo) ou `CRÍTICO` (Vermelho).
* **Geração de Recomendações:** Dispara alertas textuais dinâmicos para a tripulação com base no nível de criticidade dos sistemas. Em caso de múltiplas falhas, sugere a entrada em "Modo de Segurança".
* **Cálculo Estatístico:** Ao fim dos ciclos, o sistema calcula a média exata de uso/desgaste de cada módulo operacional.
* **Diagnóstico de Tendência:** Compara os riscos do primeiro e do último ciclo para determinar se a missão apresentou melhora, piora ou estabilidade.
* **Identificação de Gargalos:** Soma as pontuações de risco transversalmente para identificar qual das 5 áreas exigiu mais atenção da equipe.
* **Conclusão Dinâmica Automática:** Um algoritmo que avalia o histórico global da missão e os ciclos críticos para redigir um laudo final preciso da operação.

## Como executar o projeto

Pré-requisitos: Ter o Python instalado na máquina. Nenhuma biblioteca externa é necessária.

1. Faça o clone deste repositório:
```bash
git clone [https://github.com/seu-usuario/nome-do-repositorio.git](https://github.com/seu-usuario/nome-do-repositorio.git)
```

2. Acesse a pasta do projeto via terminal:
```bash
cd nome-do-repositorio
```

3. Execute o script principal:
```bash
python main.py
```
(Observação: Certifique-se de usar um terminal com suporte a cores ANSI para visualizar os alertas de status adequadamente).