# Planejador de Rotas de Entrega

CLI em Python que calcula a rota de menor custo entre dois pontos usando o algoritmo de Dijkstra. Serve como demonstração enxuta de estruturas de dados, validação de entrada e testes unitários.

## Executar

```powershell
python route_planner.py data/sample_edges.csv Centro Aeroporto
python -m unittest discover -s tests -v
```

O CSV deve ter as colunas `origem,destino,custo`. As conexões são bidirecionais por padrão.

## Decisões

- Pesos negativos são rejeitados: Dijkstra não é correto nesse cenário.
- A biblioteca retorna uma rota imutável, facilitando reuso por uma API ou interface.
- Entradas malformadas falham com mensagens específicas em vez de gerar um caminho silenciosamente errado.
