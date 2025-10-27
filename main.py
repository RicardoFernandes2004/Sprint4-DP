"""
SISTEMA DE GESTÃO DE ESTOQUE HOSPITALAR COM PROGRAMAÇÃO DINÂMICA
Gerenciamento inteligente de reagentes e descartáveis em unidades de diagnóstico
"""

import random
from functools import lru_cache
from typing import List, Tuple, Optional
from dataclasses import dataclass
from datetime import datetime, timedelta


# ==================== ESTRUTURAS DE DADOS ====================

@dataclass
class Consumo:
    """Representa um registro de consumo de insumo"""
    data: str
    insumo_id: int
    nome_insumo: str
    quantidade: int
    validade: str
    
    def __repr__(self):
        return f"[{self.data}] {self.nome_insumo} (ID:{self.insumo_id}): {self.quantidade} unidades (Val: {self.validade})"


class FilaConsumo:
    """Fila FIFO para registrar consumo diário em ordem cronológica"""
    
    def __init__(self):
        self.items = []
    
    def enqueue(self, consumo: Consumo):
        """Adiciona consumo no final da fila"""
        self.items.append(consumo)
        print(f"✓ Registrado na fila: {consumo}")
    
    def dequeue(self) -> Optional[Consumo]:
        """Remove e retorna o primeiro consumo da fila"""
        if self.is_empty():
            return None
        return self.items.pop(0)
    
    def is_empty(self) -> bool:
        return len(self.items) == 0
    
    def size(self) -> int:
        return len(self.items)
    
    def peek(self) -> Optional[Consumo]:
        """Visualiza o primeiro item sem remover"""
        return self.items[0] if not self.is_empty() else None
    
    def listar_todos(self) -> List[Consumo]:
        """Retorna todos os consumos em ordem cronológica"""
        return self.items.copy()


class PilhaConsumo:
    """Pilha LIFO para consultar consumos em ordem inversa (últimos primeiro)"""
    
    def __init__(self):
        self.items = []
    
    def push(self, consumo: Consumo):
        """Adiciona consumo no topo da pilha"""
        self.items.append(consumo)
    
    def pop(self) -> Optional[Consumo]:
        """Remove e retorna o último consumo adicionado"""
        if self.is_empty():
            return None
        return self.items.pop()
    
    def is_empty(self) -> bool:
        return len(self.items) == 0
    
    def peek(self) -> Optional[Consumo]:
        """Visualiza o topo sem remover"""
        return self.items[-1] if not self.is_empty() else None
    
    def size(self) -> int:
        return len(self.items)
    
    def listar_inverso(self) -> List[Consumo]:
        """Lista todos em ordem inversa (últimos primeiro)"""
        return self.items[::-1]


# ==================== ALGORITMOS DE BUSCA ====================

def busca_sequencial(registros: List[Consumo], insumo_id: int) -> List[Consumo]:
    """
    Busca sequencial O(n) - percorre toda a lista
    Retorna todos os consumos de um insumo específico
    """
    print(f"\n🔍 Busca Sequencial por insumo ID={insumo_id}...")
    resultados = []
    comparacoes = 0
    
    for consumo in registros:
        comparacoes += 1
        if consumo.insumo_id == insumo_id:
            resultados.append(consumo)
    
    print(f"   Comparações realizadas: {comparacoes}")
    print(f"   Registros encontrados: {len(resultados)}")
    return resultados


def busca_binaria(registros: List[Consumo], insumo_id: int) -> Optional[Consumo]:
    """
    Busca binária O(log n) - requer lista ordenada por insumo_id
    Retorna o primeiro consumo encontrado com o ID
    """
    print(f"\n🔍 Busca Binária por insumo ID={insumo_id}...")
    
    esquerda, direita = 0, len(registros) - 1
    comparacoes = 0
    
    while esquerda <= direita:
        comparacoes += 1
        meio = (esquerda + direita) // 2
        
        if registros[meio].insumo_id == insumo_id:
            print(f"   Comparações realizadas: {comparacoes}")
            print(f"   ✓ Encontrado: {registros[meio]}")
            return registros[meio]
        elif registros[meio].insumo_id < insumo_id:
            esquerda = meio + 1
        else:
            direita = meio - 1
    
    print(f"   Comparações realizadas: {comparacoes}")
    print(f"   ✗ Não encontrado")
    return None


# ==================== ALGORITMOS DE ORDENAÇÃO ====================

def merge_sort(registros: List[Consumo], chave: str = 'quantidade') -> List[Consumo]:
    """
    Merge Sort O(n log n) - estável, divide e conquista
    Ordena por quantidade consumida ou validade
    """
    if len(registros) <= 1:
        return registros
    
    meio = len(registros) // 2
    esquerda = merge_sort(registros[:meio], chave)
    direita = merge_sort(registros[meio:], chave)
    
    return merge(esquerda, direita, chave)


def merge(esquerda: List[Consumo], direita: List[Consumo], chave: str) -> List[Consumo]:
    """Função auxiliar para merge sort - combina duas listas ordenadas"""
    resultado = []
    i = j = 0
    
    while i < len(esquerda) and j < len(direita):
        valor_esq = getattr(esquerda[i], chave)
        valor_dir = getattr(direita[j], chave)
        
        if valor_esq <= valor_dir:
            resultado.append(esquerda[i])
            i += 1
        else:
            resultado.append(direita[j])
            j += 1
    
    resultado.extend(esquerda[i:])
    resultado.extend(direita[j:])
    return resultado


def quick_sort(registros: List[Consumo], chave: str = 'validade') -> List[Consumo]:
    """
    Quick Sort O(n log n) médio - in-place, usa pivô
    Ordena por validade ou quantidade
    """
    if len(registros) <= 1:
        return registros
    
    pivo = getattr(registros[len(registros) // 2], chave)
    menores = [x for x in registros if getattr(x, chave) < pivo]
    iguais = [x for x in registros if getattr(x, chave) == pivo]
    maiores = [x for x in registros if getattr(x, chave) > pivo]
    
    return quick_sort(menores, chave) + iguais + quick_sort(maiores, chave)


# ==================== PROGRAMAÇÃO DINÂMICA ====================

class GestorEstoque:
    """Sistema de otimização de estoque usando Programação Dinâmica"""
    
    def __init__(self, n_dias: int, capacidade_max: int = 500):
        self.n_dias = n_dias
        self.capacidade_max = capacidade_max
        self.demanda = self._gerar_demanda()
        
        # Custos realistas
        self.custo_pedido_fixo = 150.0  # Custo fixo por pedido
        self.custo_por_unidade = 5.0     # Custo por unidade
        self.custo_armazenamento = 0.5   # Por unidade por dia
        self.custo_falta = 50.0          # Penalidade por unidade faltante
        self.custo_desperdicio = 8.0     # Custo por unidade vencida
        
        print(f"\n📊 Sistema inicializado para {n_dias} dias")
        print(f"   Capacidade máxima: {capacidade_max} unidades")
        print(f"   Demanda total: {sum(self.demanda)} unidades")
    
    def _gerar_demanda(self) -> List[int]:
        """Gera demanda diária com padrão realista (variação semanal)"""
        demanda = []
        for dia in range(self.n_dias):
            # Dias úteis têm maior demanda
            dia_semana = dia % 7
            if dia_semana < 5:  # Segunda a sexta
                base = random.randint(30, 50)
            else:  # Fim de semana
                base = random.randint(10, 25)
            
            # Adiciona variação aleatória
            variacao = random.randint(-5, 10)
            demanda.append(max(0, base + variacao))
        
        return demanda
    
    def calcular_custo_dia(self, estoque_inicial: int, pedido: int, demanda_dia: int) -> Tuple[float, int]:
        """Calcula custo total de um dia e estoque final"""
        custo_total = 0.0
        
        # Custo de pedido
        if pedido > 0:
            custo_total += self.custo_pedido_fixo + (pedido * self.custo_por_unidade)
        
        # Estoque após pedido
        estoque_apos_pedido = estoque_inicial + pedido
        
        # Custo de armazenamento
        custo_total += estoque_apos_pedido * self.custo_armazenamento
        
        # Atender demanda
        if estoque_apos_pedido >= demanda_dia:
            estoque_final = estoque_apos_pedido - demanda_dia
        else:
            # Falta de estoque
            falta = demanda_dia - estoque_apos_pedido
            custo_total += falta * self.custo_falta
            estoque_final = 0
        
        # Desperdício (estoque muito alto vence)
        if estoque_final > self.capacidade_max * 0.8:
            excesso = estoque_final - int(self.capacidade_max * 0.8)
            custo_total += excesso * self.custo_desperdicio
        
        return custo_total, estoque_final
    
    # ========== VERSÃO RECURSIVA (TOP-DOWN) ==========
    
    @lru_cache(maxsize=None)
    def otimizar_recursivo(self, dia: int, estoque: int) -> Tuple[float, List[int]]:
        """
        Programação Dinâmica - Versão Recursiva com Memoização
        Retorna: (custo_minimo, lista_de_pedidos)
        """
        # Caso base: último dia
        if dia >= self.n_dias:
            return 0.0, []
        
        melhor_custo = float('inf')
        melhor_pedido = 0
        melhor_sequencia = []
        
        # Testar diferentes quantidades de pedido
        opcoes_pedido = range(0, min(self.capacidade_max - estoque + 1, 200), 10)
        
        for pedido in opcoes_pedido:
            if estoque + pedido > self.capacidade_max:
                continue
            
            # Custo do dia atual
            custo_dia, estoque_final = self.calcular_custo_dia(
                estoque, pedido, self.demanda[dia]
            )
            
            # Custo dos dias futuros (recursão)
            custo_futuro, sequencia_futura = self.otimizar_recursivo(dia + 1, estoque_final)
            
            custo_total = custo_dia + custo_futuro
            
            if custo_total < melhor_custo:
                melhor_custo = custo_total
                melhor_pedido = pedido
                melhor_sequencia = [pedido] + sequencia_futura
        
        return melhor_custo, melhor_sequencia
    
    # ========== VERSÃO ITERATIVA (BOTTOM-UP) ==========
    
    def otimizar_iterativo(self) -> Tuple[float, List[int]]:
        """
        Programação Dinâmica - Versão Iterativa (Bottom-up)
        Retorna: (custo_minimo, lista_de_pedidos)
        """
        # dp[dia][estoque] = (custo_minimo, pedido_otimo)
        dp = [[None for _ in range(self.capacidade_max + 1)] for _ in range(self.n_dias + 1)]
        
        # Caso base: último dia
        for estoque in range(self.capacidade_max + 1):
            dp[self.n_dias][estoque] = (0.0, 0)
        
        # Preencher tabela de trás para frente
        for dia in range(self.n_dias - 1, -1, -1):
            for estoque in range(self.capacidade_max + 1):
                melhor_custo = float('inf')
                melhor_pedido = 0
                
                # Testar diferentes quantidades de pedido
                opcoes_pedido = range(0, min(self.capacidade_max - estoque + 1, 200), 10)
                
                for pedido in opcoes_pedido:
                    if estoque + pedido > self.capacidade_max:
                        continue
                    
                    # Custo do dia atual
                    custo_dia, estoque_final = self.calcular_custo_dia(
                        estoque, pedido, self.demanda[dia]
                    )
                    
                    # Custo dos dias futuros (já calculado)
                    custo_futuro = dp[dia + 1][estoque_final][0]
                    
                    custo_total = custo_dia + custo_futuro
                    
                    if custo_total < melhor_custo:
                        melhor_custo = custo_total
                        melhor_pedido = pedido
                
                dp[dia][estoque] = (melhor_custo, melhor_pedido)
        
        # Reconstruir sequência de pedidos
        sequencia_pedidos = []
        estoque_atual = 0
        
        for dia in range(self.n_dias):
            pedido = dp[dia][estoque_atual][1]
            sequencia_pedidos.append(pedido)
            _, estoque_atual = self.calcular_custo_dia(
                estoque_atual, pedido, self.demanda[dia]
            )
        
        custo_total = dp[0][0][0]
        return custo_total, sequencia_pedidos


# ==================== GERADOR DE DADOS ====================

def gerar_dados_consumo(n_dias: int = 30) -> List[Consumo]:
    """Gera dados sintéticos de consumo para teste"""
    insumos = [
        "Reagente PCR",
        "Luvas Descartáveis",
        "Seringas 5ml",
        "Álcool 70%",
        "Swabs Estéreis"
    ]
    
    consumos = []
    data_inicial = datetime.now()
    
    for dia in range(n_dias):
        data = (data_inicial + timedelta(days=dia)).strftime("%Y-%m-%d")
        
        for insumo_id, nome in enumerate(insumos, start=1):
            quantidade = random.randint(5, 50)
            validade = (data_inicial + timedelta(days=dia + random.randint(30, 180))).strftime("%Y-%m-%d")
            
            consumo = Consumo(
                data=data,
                insumo_id=insumo_id,
                nome_insumo=nome,
                quantidade=quantidade,
                validade=validade
            )
            consumos.append(consumo)
    
    return consumos


# ==================== SISTEMA PRINCIPAL ====================

def main():
    print("=" * 80)
    print("🏥 SISTEMA DE GESTÃO DE ESTOQUE HOSPITALAR - PROGRAMAÇÃO DINÂMICA")
    print("=" * 80)
    
    # ========== PARTE 1: ESTRUTURAS DE DADOS ==========
    print("\n" + "=" * 80)
    print("📦 PARTE 1: ESTRUTURAS DE DADOS (Fila e Pilha)")
    print("=" * 80)
    
    # Gerar dados de consumo
    consumos = gerar_dados_consumo(n_dias=15)
    
    # Fila: Registrar consumos cronologicamente
    print("\n🔄 FILA - Registro Cronológico de Consumo:")
    fila = FilaConsumo()
    for consumo in consumos[:10]:  # Primeiros 10 para demonstração
        fila.enqueue(consumo)
    
    print(f"\n📊 Total na fila: {fila.size()} registros")
    print(f"🔍 Primeiro da fila: {fila.peek()}")
    
    # Pilha: Consultar últimos consumos
    print("\n\n📚 PILHA - Consulta em Ordem Inversa (Últimos Primeiro):")
    pilha = PilhaConsumo()
    for consumo in consumos[:10]:
        pilha.push(consumo)
    
    print(f"📊 Total na pilha: {pilha.size()} registros")
    print(f"🔍 Topo da pilha (último adicionado): {pilha.peek()}")
    
    print("\n🔄 Removendo últimos 3 consumos da pilha:")
    for _ in range(3):
        removido = pilha.pop()
        print(f"   ← {removido}")
    
    # ========== PARTE 2: ALGORITMOS DE BUSCA ==========
    print("\n" + "=" * 80)
    print("🔍 PARTE 2: ALGORITMOS DE BUSCA")
    print("=" * 80)
    
    todos_consumos = fila.listar_todos()
    
    # Busca Sequencial
    resultados_seq = busca_sequencial(todos_consumos, insumo_id=3)
    print(f"\n✓ Encontrados {len(resultados_seq)} registros de '{resultados_seq[0].nome_insumo if resultados_seq else 'N/A'}'")
    
    # Busca Binária (requer ordenação por insumo_id)
    print("\n📊 Ordenando por insumo_id para busca binária...")
    consumos_ordenados = sorted(todos_consumos, key=lambda x: x.insumo_id)
    resultado_bin = busca_binaria(consumos_ordenados, insumo_id=2)
    
    # ========== PARTE 3: ALGORITMOS DE ORDENAÇÃO ==========
    print("\n" + "=" * 80)
    print("📊 PARTE 3: ALGORITMOS DE ORDENAÇÃO")
    print("=" * 80)
    
    # Merge Sort por quantidade
    print("\n🔀 MERGE SORT - Ordenando por quantidade consumida:")
    ordenado_merge = merge_sort(todos_consumos.copy(), chave='quantidade')
    print(f"   Top 5 maiores consumos:")
    for consumo in ordenado_merge[-5:][::-1]:
        print(f"      • {consumo.nome_insumo}: {consumo.quantidade} unidades")
    
    # Quick Sort por validade
    print("\n⚡ QUICK SORT - Ordenando por validade:")
    ordenado_quick = quick_sort(todos_consumos.copy(), chave='validade')
    print(f"   5 insumos com validade mais próxima:")
    for consumo in ordenado_quick[:5]:
        print(f"      • {consumo.nome_insumo}: vence em {consumo.validade}")
    
    # ========== PARTE 4: PROGRAMAÇÃO DINÂMICA ==========
    print("\n" + "=" * 80)
    print("🧠 PARTE 4: PROGRAMAÇÃO DINÂMICA - OTIMIZAÇÃO DE ESTOQUE")
    print("=" * 80)
    
    gestor = GestorEstoque(n_dias=20, capacidade_max=300)
    
    print("\n📈 Demanda prevista para os próximos 20 dias:")
    print(f"   {gestor.demanda}")
    
    # Versão Recursiva
    print("\n🔄 VERSÃO RECURSIVA (Top-Down com Memoização):")
    print("   Calculando...")
    custo_rec, pedidos_rec = gestor.otimizar_recursivo(0, 0)
    print(f"   ✓ Custo total mínimo: R$ {custo_rec:,.2f}")
    print(f"   ✓ Sequência de pedidos: {pedidos_rec}")
    
    # Versão Iterativa
    print("\n🔁 VERSÃO ITERATIVA (Bottom-Up):")
    print("   Calculando...")
    custo_iter, pedidos_iter = gestor.otimizar_iterativo()
    print(f"   ✓ Custo total mínimo: R$ {custo_iter:,.2f}")
    print(f"   ✓ Sequência de pedidos: {pedidos_iter}")
    
    # Validação
    print("\n✅ VALIDAÇÃO - Comparando ambas as versões:")
    print(f"   Recursivo: R$ {custo_rec:,.2f}")
    print(f"   Iterativo: R$ {custo_iter:,.2f}")
    diferenca = abs(custo_rec - custo_iter)
    if diferenca < 0.01:
        print(f"   ✓ SUCESSO! Ambas produzem o mesmo resultado!")
    else:
        print(f"   ⚠ Diferença: R$ {diferenca:,.2f}")
    
    # Estatísticas finais
    print("\n" + "=" * 80)
    print("📊 ESTATÍSTICAS FINAIS")
    print("=" * 80)
    print(f"   Total de pedidos realizados: {sum(1 for p in pedidos_iter if p > 0)}")
    print(f"   Total de unidades pedidas: {sum(pedidos_iter)}")
    print(f"   Total de unidades consumidas: {sum(gestor.demanda)}")
    print(f"   Economia vs. pedido diário: R$ {(sum(gestor.demanda) * gestor.custo_por_unidade + gestor.n_dias * gestor.custo_pedido_fixo) - custo_iter:,.2f}")
    
    print("\n" + "=" * 80)
    print("✅ SISTEMA EXECUTADO COM SUCESSO!")
    print("=" * 80)


if __name__ == "__main__":
    main()