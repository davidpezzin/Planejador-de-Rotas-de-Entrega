# Planejador de Rotas de Entrega

[![Python](https://img.shields.io/badge/python-3.10%2B-blue)]()
[![License: MIT](https://img.shields.io/badge/license-MIT-green)]()

Uma ferramenta em Python para planejar rotas de entrega otimizadas, reduzindo custo, distância e tempo de entrega. Projetado para ser modular, fácil de configurar e extensível para diferentes cenários (TSP/VRP, janelas de tempo, capacidade de veículos, múltiplos depósitos).

---

## Principais funcionalidades

- Geração de rotas otimizadas a partir de uma lista de entregas
- Suporte a restrições comuns: capacidade do veículo, janelas de tempo, número de veículos
- Formatos de entrada/saída flexíveis (CSV, JSON, GeoJSON)
- Exportação de resultados em mapas interativos (Folium) e relatórios em JSON/CSV
- Módulo de simulação/avaliação para comparar heurísticas e solvers

---

## Requisitos

- Python 3.10+
- Pip
- Recomenda-se criar um ambiente virtual (venv/conda)

---

## Instalação rápida

1. Clone o repositório:
   git clone https://github.com/davidpezzin/Planejador-de-Rotas-de-Entrega.git
2. Entre na pasta do projeto:
   cd Planejador-de-Rotas-de-Entrega
3. Crie e ative um ambiente virtual:
   python -m venv venv
   - macOS/Linux: source venv/bin/activate
   - Windows: venv\Scripts\activate
4. Instale dependências:
   pip install -r requirements.txt

> Se o projeto não tiver `requirements.txt` ainda, adicione as dependências que usar (por exemplo: ortools, pandas, geopandas, folium, pytest).

---

## Uso (exemplos)

Observação: substitua `src/main.py` ou `planner.py` pelo nome do script principal do seu projeto.

- Executando via CLI:
  python src/main.py --input data/entregas.csv --output results/rotas.json --solver ortools

- Executando como módulo:
  from planner import Planner
  planner = Planner(config="config.yaml")
  planner.load_deliveries("data/entregas.csv")
  routes = planner.solve()
  planner.save(routes, "results/rotas.json")

Exemplo de linha de comando com parâmetros comuns:
--input <arquivo_csv> --output <arquivo_saida> --vehicles 3 --capacity 100 --metric distance|time --solver ortools|greedy

---

## Formato esperado dos dados de entrada

CSV (colunas sugeridas):
- id: identificador da entrega
- address: endereço (opcional se usar lat/lon)
- latitude, longitude: coordenadas (preferível)
- demand: volume/peso
- earliest, latest: janelas de tempo (opcional)

Exemplo:
id,latitude,longitude,demand,earliest,latest
1,-23.55052,-46.633308,10,08:00,12:00
2,-23.5587,-46.6253,5,09:00,17:00

---

## Configuração (config.yaml exemplo)

```yaml
solver: ortools
vehicles:
  - id: V1
    capacity: 100
    start: [-23.55, -46.63]
metric: distance
time_windows: true
output:
  json: results/rotas.json
  map: results/rotas_map.html
```

---

## Formatos de saída

- JSON/CSV com rotas por veículo (sequência de paradas, distância e tempo estimado)
- GeoJSON / HTML com mapa interativo (Folium) para visualização
- Relatório com métricas: distância total, tempo total, utilização de veículos

---

## Testes e qualidade

- Testes: pytest
  pytest tests/
- Linters: flake8, black
  black .
  flake8 .

---

## Boas práticas / sugestões de melhorias

- Integrar solver de VRP (OR-Tools) para casos mais complexos
- Adicionar cache de distâncias usando APIs (OSRM, Google Maps) ou matriz local
- Implementar interface web simples (Flask/FastAPI) para upload de CSV e visualização
- Suporte a múltiplos depósitos e rota de retorno

---

## Contribuindo

1. Fork do projeto
2. Crie uma branch: git checkout -b feat/minha-melhora
3. Faça commits claros e testes
4. Abra um Pull Request descrevendo a mudança

Siga o padrão de código (PEP8) e adicione testes para funcionalidades novas.

---

## Licença

MIT (ajuste conforme desejar)

---

## Autor / Contato

Desenvolvido por davidpezzin  
GitHub: https://github.com/davidpezzin

---

## Roadmap (ideias)
- Integração com OR-Tools para VRP com janelas de tempo
- Interface web para criação e visualização de rotas
- Comparador de heurísticas com relatório automático
