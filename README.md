# Sudoku × Grafos

Resolução do Sudoku por **coloração de grafos**: cada célula é um vértice, cada número é uma cor, e resolver o tabuleiro é encontrar uma coloração própria com 9 cores que respeite as pistas.

**Acesse:** https://lucas-oguido.github.io/sudoku-grafos/ (funciona no computador e no celular)

Projeto da disciplina de **Matemática Discreta** — Ciência de Dados e Inteligência Artificial, UTFPR Campus Londrina.
Professor: Alireza Mohebi Ashtiani.
Autores: Lucas Gabriel Oguido e Luisa Bernardino Lulu.

![O Sudoku como grafo colorido](fig1_grafo.png)

## Modelagem

- **Vértices:** as 81 células do tabuleiro.
- **Arestas:** ligam células da mesma linha, coluna ou bloco 3×3. Cada vértice tem grau 20, e o grafo tem 810 arestas.
- **Cores:** os números de 1 a 9. Cada linha é um clique K9, então o número cromático é 9.
- **Pistas:** vértices pré-coloridos, cujas cores não podem mudar.

## Funcionalidades

- Escolha de 17 a 81 pistas e geração de tabuleiros válidos com pistas aleatórias (com opção de solução única).
- Resolução por coloração com três algoritmos: **DSatur com retrocesso** (com reinícios aleatórios contra a "cauda pesada" nos tabuleiros grandes), backtracking simples e guloso Welsh-Powell.
- Pistas e valores encontrados com visual diferente (modo números ou modo cores); tempo de execução, tentativas e retrocessos.
- Animação do processo de coloração e desenho do grafo (vértices e arestas de cada célula).
- Árvore de busca do backtracking, verificação de unicidade e validação de todas as arestas.
- Modo de jogo manual com anotações, desfazer, contador de erros, recorde e **dicas que seguem a regra do DSatur** (revela o vértice mais saturado e explica por quê).
- Variantes que só mudam as arestas: Sudoku X, Hyper Sudoku, Mini 4×4 e Gigante 16×16.
- Classificador de dificuldade e laboratório estatístico que compara os algoritmos em centenas de tabuleiros.
- E uma fase secreta com 9 gatinhos em pixel art. 🐱

## Arquivos

| Arquivo | Conteúdo |
|---|---|
| `index.html` | O aplicativo completo (HTML, CSS e JavaScript em um único arquivo, sem dependências) |
| `Relatorio_Sudoku_Coloracao_de_Grafos.pdf` | Relatório do projeto |
| `gerar_figuras.py` | Script Python (NetworkX + Matplotlib) que gera as figuras do relatório e confere a solução |
| `dados_laboratorio.csv` | Dados do experimento: 50 tabuleiros por quantidade de pistas, três algoritmos |
| `fig1_grafo.png`, `fig2_comparacao.png` | Figuras do relatório |

## Como rodar

- **App:** abra o `index.html` em qualquer navegador, ou use o link acima.
- **Figuras:** `pip install networkx matplotlib` e depois `python gerar_figuras.py`.

![Comparação dos algoritmos](fig2_comparacao.png)
