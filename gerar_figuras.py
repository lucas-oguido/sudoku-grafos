"""
Sudoku por coloração de grafos — figuras do relatório
Matemática Discreta · UTFPR Londrina · Ciência de Dados e IA

Gera, com NetworkX e Matplotlib:
  fig1_grafo.png        o Sudoku 9x9 como grafo G = (V, E), colorido pela solução
  fig2_comparacao.png   esforço dos algoritmos x quantidade de pistas (dados do app)

Uso:  python gerar_figuras.py
Requer: networkx, matplotlib (pip install networkx matplotlib)
O arquivo dados_laboratorio.csv é o CSV exportado pela aba LABORATÓRIO do app.
"""
import csv
import statistics
from collections import defaultdict
from pathlib import Path

import matplotlib.pyplot as plt
import networkx as nx
from matplotlib.patches import Rectangle, FancyArrowPatch

AQUI = Path(__file__).parent
CORES = ['#e5383b', '#f48c06', '#e0b000', '#2b9348', '#00a3a3', '#2667ff', '#7b2cbf', '#e0479e', '#8d5a2b']

# Exemplo da Figura 1 do enunciado (0 = célula vazia)
EXEMPLO = [5,3,0,0,7,0,0,0,0, 6,0,0,1,9,5,0,0,0, 0,9,8,0,0,0,0,6,0,
           8,0,0,0,6,0,0,0,3, 4,0,0,8,0,3,0,0,1, 7,0,0,0,2,0,0,0,6,
           0,6,0,0,0,0,2,8,0, 0,0,0,4,1,9,0,0,5, 0,0,0,0,8,0,0,7,9]


def grafo_sudoku():
    """81 vértices; aresta entre células da mesma linha, coluna ou bloco 3x3."""
    G = nx.Graph()
    G.add_nodes_from(range(81))
    for u in range(81):
        for v in range(u + 1, 81):
            ru, cu, rv, cv = u // 9, u % 9, v // 9, v % 9
            if ru == rv or cu == cv or (ru // 3, cu // 3) == (rv // 3, cv // 3):
                G.add_edge(u, v)
    return G


def dsatur_backtracking(G, pistas):
    """Coloração com DSatur + retrocesso, respeitando os vértices pré-coloridos (pistas)."""
    cor = {v: c for v, c in enumerate(pistas) if c}
    contagem = {'tentativas': 0, 'retrocessos': 0}

    def proibidas(v):
        return {cor[u] for u in G[v] if u in cor}

    def escolhe():
        livres = [v for v in G if v not in cor]
        if not livres:
            return None
        # maior saturação; empate: mais vizinhos ainda sem cor
        return max(livres, key=lambda v: (len(proibidas(v)), sum(1 for u in G[v] if u not in cor), -v))

    def busca():
        v = escolhe()
        if v is None:
            return True
        for c in range(1, 10):
            if c in proibidas(v):
                continue
            contagem['tentativas'] += 1
            cor[v] = c
            if busca():
                return True
            del cor[v]
            contagem['retrocessos'] += 1
        return False

    busca()
    return cor, contagem


def validar(G, cor):
    conflitos = sum(1 for u, v in G.edges if cor.get(u) and cor.get(u) == cor.get(v))
    vazios = sum(1 for v in G if not cor.get(v))
    return conflitos, vazios


def figura_grafo(G, cor):
    fig, (a, b) = plt.subplots(1, 2, figsize=(12, 6.2))
    pos = {v: (v % 9, -(v // 9)) for v in G}
    centro = 40  # linha 5, coluna 5
    viz = set(G[centro])

    # (a) vizinhança de um vértice na disposição do tabuleiro
    for i in range(10):
        lw = 2.2 if i % 3 == 0 else .5
        a.plot([i - .5, i - .5], [.5, -8.5], color='#222', lw=lw, zorder=0)
        a.plot([-.5, 8.5], [-i + .5, -i + .5], color='#222', lw=lw, zorder=0)
    for u in viz:
        ru, cu = u // 9, u % 9
        rad = .35 if (ru == 4 or cu == 4) else 0
        a.add_patch(FancyArrowPatch(pos[centro], pos[u], arrowstyle='-', connectionstyle=f'arc3,rad={rad}',
                                    color='#555', lw=1, zorder=1))
    for v in G:
        x, y = pos[v]
        destaque = v == centro or v in viz
        a.scatter(x, y, s=330, color=CORES[cor[v] - 1], alpha=1 if destaque else .18,
                  edgecolors='black' if EXEMPLO[v] else 'white', linewidths=2 if EXEMPLO[v] else .8, zorder=2)
        a.text(x, y, str(cor[v]), ha='center', va='center', fontsize=8, fontweight='bold',
               color='white', alpha=1 if destaque else .4, zorder=3)
    a.add_patch(Rectangle((3.5, -4.5), 1, 1, fill=False, lw=2.5, ec='black', zorder=4))
    a.set_title('(a) As 20 arestas do vértice da linha 5, coluna 5', fontsize=11)
    a.set_aspect('equal'); a.axis('off')

    # (b) grafo completo em disposição circular
    posc = nx.circular_layout(G)
    nx.draw_networkx_edges(G, posc, ax=b, width=.25, alpha=.35, edge_color='#555')
    nx.draw_networkx_nodes(G, posc, ax=b, node_size=70, node_color=[CORES[cor[v] - 1] for v in G],
                           edgecolors=['black' if EXEMPLO[v] else 'white' for v in G], linewidths=1)
    b.set_title(f'(b) Grafo completo: {G.number_of_nodes()} vértices, {G.number_of_edges()} arestas', fontsize=11)
    b.set_aspect('equal'); b.axis('off')

    fig.text(.5, .02, 'Cor de cada vértice = número da célula na solução. Borda preta = pista (vértice pré-colorido).',
             ha='center', fontsize=10)
    fig.tight_layout(rect=(0, .05, 1, .97))
    fig.savefig(AQUI / 'fig1_grafo.png', dpi=200, bbox_inches='tight', pad_inches=.15)
    plt.close(fig)


def figura_comparacao():
    arq = AQUI / 'dados_laboratorio.csv'
    if not arq.exists():
        print('dados_laboratorio.csv não encontrado: exporte o CSV da aba LABORATÓRIO do app.')
        return
    tent, ok_gr, unica = defaultdict(lambda: defaultdict(list)), defaultdict(list), defaultdict(list)
    with open(arq, encoding='utf-8') as f:
        for r in csv.DictReader(f):
            k = int(r['pistas'])
            if r['algoritmo'] == 'gr':
                ok_gr[k].append(int(r['resolveu']))
                if r['solucao_unica'] != '':
                    unica[k].append(int(r['solucao_unica']))
            else:
                tent[r['algoritmo']][k].append(int(r['tentativas']))
    ks = sorted(ok_gr)
    fig, (a, b) = plt.subplots(1, 2, figsize=(12, 3.9))
    for alg, nome, c in [('bt', 'Backtracking simples', '#d6336c'), ('ds', 'Backtracking com DSatur', '#0b7fa6')]:
        kp = [k for k in ks if k < 81]  # com 81 pistas não há o que colorir (0 tentativas)
        med = [statistics.median(tent[alg][k]) for k in kp]
        a.plot(kp, med, marker='o', color=c, lw=2, label=nome)
    a.set_yscale('log'); a.set_xlabel('Quantidade de pistas'); a.set_ylabel('Tentativas de cor (mediana, escala log)')
    a.set_title('(a) Esforço de busca', fontsize=11); a.grid(alpha=.3); a.legend(frameon=False)
    b.plot(ks, [100 * sum(ok_gr[k]) / len(ok_gr[k]) for k in ks], marker='o', color='#b07a00', lw=2, label='Guloso resolveu')
    b.plot(ks, [100 * sum(unica[k]) / max(1, len(unica[k])) for k in ks], marker='o', color='#7b4fd6', lw=2, label='Solução única')
    b.set_ylim(-3, 103); b.set_xlabel('Quantidade de pistas'); b.set_ylabel('% dos tabuleiros')
    b.set_title('(b) Guloso e unicidade', fontsize=11); b.grid(alpha=.3); b.legend(frameon=False)
    n = len(ok_gr[ks[0]])
    fig.text(.5, .01, f'{n} tabuleiros aleatórios por quantidade de pistas (Sudoku clássico 9x9).', ha='center', fontsize=10)
    fig.tight_layout(rect=(0, .04, 1, 1))
    fig.savefig(AQUI / 'fig2_comparacao.png', dpi=200, bbox_inches='tight', pad_inches=.15)
    plt.close(fig)


if __name__ == '__main__':
    G = grafo_sudoku()
    assert G.number_of_edges() == 810 and all(d == 20 for _, d in G.degree())
    cor, cont = dsatur_backtracking(G, EXEMPLO)
    conflitos, vazios = validar(G, cor)
    print(f'|V| = {G.number_of_nodes()}, |E| = {G.number_of_edges()}, grau = 20')
    print(f'DSatur: {cont["tentativas"]} tentativas, {cont["retrocessos"]} retrocessos')
    print(f'Validação: {conflitos} arestas com cores iguais, {vazios} vértices sem cor')
    figura_grafo(G, cor)
    figura_comparacao()
    print('Figuras salvas: fig1_grafo.png, fig2_comparacao.png')
