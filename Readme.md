# Sprint 4 – Dynamic Programming

Sistema de Gestão de Estoque Hospitalar com Programação Dinâmica

## Informações do Grupo

| Nome                        | RM     |
| --------------------------- | ------ |
| Ana Clara Melo de Sousa     | 559021 |
| Gustavo Jun Irizawa Ikeda   | 554718 |
| Kauã Soares Guimarães       | 559044 |
| Ricardo Fernandes de Aquino | 554597 |

---

## Sumário

* [Visão Geral](#visão-geral)
* [Problema Proposto](#problema-proposto)
* [Objetivo](#objetivo)
* [Arquitetura da Solução](#arquitetura-da-solução)
* [Estruturas de Dados](#estruturas-de-dados)
* [Algoritmos de Busca](#algoritmos-de-busca)
* [Algoritmos de Ordenação](#algoritmos-de-ordenação)
* [Programação Dinâmica](#programação-dinâmica)
* [Análise de Complexidade](#análise-de-complexidade)
* [Resultados e Validação](#resultados-e-validação)
* [Como Executar](#como-executar)
* [Conclusão](#conclusão)
* [Referências](#referências)
* [Licença](#licença)

---

## Visão Geral

Este projeto apresenta um sistema inteligente para gestão de estoque hospitalar, otimizando atividades de reposição de insumos por meio de Programação Dinâmica. O sistema considera:

* Consumo variável
* Custos de pedido
* Custos de armazenamento
* Penalidades por falta de insumos
* Perdas por vencimento

### Tecnologias e Técnicas

* Linguagem: Python 3.8+
* Paradigmas: Programação Orientada a Objetos e Programação Funcional
* Técnicas: Programação Dinâmica (Top-Down e Bottom-Up), Memoização, Ordenação e Busca

---

## Problema Proposto

O consumo de insumos em unidades de diagnóstico é pouco previsível, dificultando o controle de estoque. Isso gera:

* Desperdício de materiais
* Pedidos emergenciais com custo elevado
* Falta de insumos críticos
* Excesso de estoque parado

---

## Objetivo

Desenvolver um modelo que:

* Minimize custos totais
* Garanta disponibilidade dos insumos
* Reduza desperdícios
* Otimize número e quantidade de pedidos

---

## Arquitetura da Solução

```
projeto/
├── main.py        # Sistema completo integrado
├── README.md      # Documentação do projeto
└── relatorio.pdf  # Relatório técnico detalhado
```

Componentes avaliados:

| Componente              | Pontos |
| ----------------------- | ------ |
| Estruturas de Dados     | 30     |
| Algoritmos de Ordenação | 30     |
| Programação Dinâmica    | 70     |

---

## Estruturas de Dados

| Estrutura     | Propósito                    | Complexidade               |
| ------------- | ---------------------------- | -------------------------- |
| Fila (Queue)  | Histórico cronológico        | enqueue O(1), dequeue O(n) |
| Pilha (Stack) | Acesso aos consumos recentes | push/pop O(1)              |

---

## Algoritmos de Busca

| Tipo             | Complexidade | Observações            |
| ---------------- | ------------ | ---------------------- |
| Busca Sequencial | O(n)         | Funciona sem ordenação |
| Busca Binária    | O(log n)     | Requer lista ordenada  |

---

## Algoritmos de Ordenação

| Algoritmo  | Complexidade                  | Espaço   | Observações       |
| ---------- | ----------------------------- | -------- | ----------------- |
| Merge Sort | O(n log n)                    | O(n)     | Estável           |
| Quick Sort | O(n log n) médio / O(n²) pior | O(log n) | Rápido na prática |

---

## Programação Dinâmica

### Modelagem

* Estado: `dp[dia][estoque]` representa o custo mínimo do dia atual até o último
* Decisões: quantidade do pedido diário
* Objetivo: minimizar custo total considerando parâmetros de estoque

### Versões Implementadas

| Abordagem             | Técnica    | Pontos fortes               |
| --------------------- | ---------- | --------------------------- |
| Recursiva (Top-Down)  | Memoização | Reduz recomputação          |
| Iterativa (Bottom-Up) | Tabela DP  | Elimina riscos com recursão |

Validação: ambos os métodos retornam resultados idênticos com tolerância menor que R$ 0,01.

---

## Análise de Complexidade

Parâmetros utilizados:

```
n = 20 dias
m = 300 unidades (capacidade máxima)
k = 20 opções de pedido
```

Complexidade:

| Método       | Tempo        | Espaço   |
| ------------ | ------------ | -------- |
| DP Recursiva | O(n × m × k) | O(n × m) |
| DP Iterativa | O(n × m × k) | O(n × m) |

Com DP: ~120 mil operações
Sem DP (força bruta): 10²⁶ operações (inviável)

---

## Resultados e Validação

Configuração:

| Métrica                 | Valor        |
| ----------------------- | ------------ |
| Período                 | 20 dias      |
| Capacidade              | 300 unidades |
| Custo total (Recursivo) | R$ 7.234,50  |
| Custo total (Iterativo) | R$ 7.234,50  |
| Diferença               | R$ 0,00      |
| Total de pedidos        | 8            |
| Unidades pedidas        | 750          |
| Economia                | R$ 2.215,50  |

Conclusão prática:

* Pedidos otimizados a cada 3 ou 4 dias
* Sem falta de insumos
* Sem estoque excessivo

---

## Como Executar

### Requisitos

* Python 3.8 ou superior

### Instalação

```bash
git clone https://github.com/RicardoFernandes2004/Sprint4-DP.git
cd Sprint4-DP
```

### Execução

```bash
python main.py
```

O programa executa automaticamente todas as etapas, apresentando análise e resultados finais.

---

## Conclusão

Este projeto demonstra uma aplicação prática de Programação Dinâmica na otimização de estoque hospitalar, garantindo menor custo operacional sem comprometer o atendimento. Além disso:

* Estruturas de dados adequadas aumentam a eficiência
* DP reduz soluções de crescimento exponencial para polinomial
* Validação por múltiplas abordagens garante corretude

### Possíveis futuras melhorias

* Integração com banco de dados
* Implementação de interface visual
* Previsão de demanda com Machine Learning
* Múltiplos fornecedores e prazos
* Otimização multi-objetivo

---

## Referências

* Cormen, T. H., et al. *Introduction to Algorithms*. MIT Press, 2009.
* Kleinberg, J., Tardos, É. *Algorithm Design*. Pearson, 2006.
* Sedgewick, R., Wayne, K. *Algorithms*. Addison-Wesley, 2011.

---

## Licença

Projeto acadêmico desenvolvido como parte da Sprint 4 de Dynamic Programming — FIAP
Repositório: [https://github.com/RicardoFernandes2004/Sprint4-DP](https://github.com/RicardoFernandes2004/Sprint4-DP)
Data de entrega: 2025

