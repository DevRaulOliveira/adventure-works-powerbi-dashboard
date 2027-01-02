<a id="topo"></a>

# Painel de performance comercial Adventure Works

<img width="1800" height="556" alt="image" src="https://github.com/user-attachments/assets/a40568a9-a764-4205-b1a8-c5bed64be5ac" />

**▶ [Painel interativo](https://devrauloliveira.github.io/adventure-works-powerbi-dashboard/)**

---


<a id="pt"></a>
 
## 🇧🇷 Português
 
### 📌 Sobre o projeto
 
Projeto de Business Intelligence sobre as vendas da Adventure Works, uma empresa fictícia. Uma planilha consolidada alimenta duas entregas: um dashboard no Power BI e um painel web interativo em HTML, gerado com Python.
 
> **Atenção:** preços, custos, descontos, frete, prazos e envios são sintéticos. Os indicadores que dependem deles são fictícios.
 
### 🗂️ Fonte de dados
 
[vendas_adventure_works.xlsx](data/raw/vendas_adventure_works.xlsx), com 9 abas e dados estáticos. São 4.995 pedidos feitos de janeiro de 2010 a julho de 2017, em Argentina, Brasil, Chile e Colômbia.
 
- [Dicionário de dados e regras de negócio](docs/dicionario-de-dados.md)
- [Indicadores (KPIs)](docs/kpis.md)
 
### ⚙️ Desenvolvimento
 
1. **Conexão:** `indicadores.py` lê a aba `fPedidos` com pandas. No Power BI, a conexão usa Power Query (linguagem M).
2. **Tratamento:** colunas padronizadas e datas convertidas.
3. **Modelagem:** indicadores em Python no painel web; relacionamentos e medidas DAX no Power BI.
4. **Visualização:** `painel.py` gera um HTML com Plotly; o Power BI tem dashboard próprio.
5. **Testes:** `pytest` confere os dados e os indicadores.
 
### 🔀 Fluxo do projeto
 
```mermaid
flowchart TD
    A[("vendas_adventure_works.xlsx")] --> B["indicadores.py"]
    B --> C["painel.py"]
    C --> D["docs/index.html"]
    A --> E["Power Query"]
    E --> F["Modelagem e DAX"]
    F --> G(["Dashboard Power BI"])
```
 
### ✨ Funcionalidades
 
- **Painel web:** filtros de Ano, Mês, País e Código do item
- Visão diária ao escolher Ano e Mês
- Cartões, receita e custo, pedidos, mapa por país e curva ABC
- Abre no navegador sem instalação (o mapa precisa de internet)
- **Power BI:** página inicial, botões de navegação e guias informativas
 
Os dois painéis podem mostrar valores anuais diferentes por usarem datas diferentes. Veja os [detalhes](docs/kpis.md#diferenças-em-relação-ao-power-bi).
 
### 💼 Valor gerado e ganhos de negócio
 
| Entrega | Ganho potencial |
|---|---|
| Painel web em um único arquivo | Acesso sem licença ou instalação |
| Filtros por período, país e item | Análise de recortes específicos |
| Regras de negócio documentadas | Leitura consistente dos indicadores |
| Testes automatizados | Menor risco de erro nos cálculos |
 
> **Nota:** projeto de estudo. Os ganhos são potenciais e não foram medidos.
 
### 🛠️ Tecnologias utilizadas
 
| Tecnologia | Finalidade |
|---|---|
| Python, pandas, openpyxl | Leitura e cálculo |
| Plotly, HTML, CSS, JavaScript | Painel web |
| pytest | Testes |
| Power BI, Linguagem M, DAX | Dashboard |
| Excel | Fonte de dados |
 
### 🔗 Acesso
 
- [Dashboard no Power BI](https://app.powerbi.com/view?r=eyJrIjoiMWE4NzgzZjItN2NmMS00NzZhLWIwNWEtNzUyMTU2OTMwNWNmIiwidCI6ImNmNzJlMmJkLTdhMmItNDc4My1iZGViLTM5ZDU3YjA3Zjc2ZiIsImMiOjR9&embedImagePlaceholder=true)
- Painel web: baixe [docs/index.html](docs/index.html) e abra no navegador.
 
Para gerar o painel e rodar os testes, na raiz do projeto:
 
```bash
pip install -r requirements.txt
python scripts/painel.py
python -m pytest
```
 
### 📚 Aprendizados
 
A experiência diária com Power BI motivou um design mais elaborado, para quebrar a ideia de que a ferramenta é apenas um Excel mais "bonito".
 
[⬆️ Voltar ao topo](#topo)
 
---
 
<a id="en"></a>


**▶ [Interactive Dashboard](https://devrauloliveira.github.io/adventure-works-powerbi-dashboard/)**
 
## 🇺🇸 English
 
### 📌 About the project
 
A Business Intelligence project on the sales of Adventure Works, a fictional company. One consolidated workbook feeds two deliverables: a Power BI dashboard and an interactive HTML dashboard built with Python.
 
> **Note:** prices, costs, discounts, freight, deadlines and shipping dates are synthetic. Metrics that depend on them are fictional.
 
### 🗂️ Data source
 
[vendas_adventure_works.xlsx](data/raw/vendas_adventure_works.xlsx), a static workbook with 9 sheets. It holds 4,995 orders placed from January 2010 to July 2017 in Argentina, Brazil, Chile and Colombia.
 
- [Data dictionary and business rules](docs/dicionario-de-dados.md) (in Portuguese)
- [KPI catalog](docs/kpis.md) (in Portuguese)
 
### ⚙️ Development
 
1. **Connection:** `indicadores.py` reads the `fPedidos` sheet with pandas. Power BI connects through Power Query (M language).
2. **Preparation:** standardized columns and converted dates.
3. **Modeling:** metrics in Python for the web dashboard; relationships and DAX measures in Power BI.
4. **Visualization:** `painel.py` builds an HTML page with Plotly; Power BI has its own dashboard.
5. **Testing:** `pytest` checks the data and the metrics.
 
### 🔀 Project flow
 
```mermaid
flowchart TD
    A[("vendas_adventure_works.xlsx")] --> B["indicadores.py"]
    B --> C["painel.py"]
    C --> D["docs/index.html"]
    A --> E["Power Query"]
    E --> F["Modeling and DAX"]
    F --> G(["Power BI dashboard"])
```
 
### ✨ Features
 
- **Web dashboard:** Year, Month, Country and Item code filters
- Daily view when both Year and Month are selected
- KPI cards, revenue and cost, orders, country map and ABC curve
- Opens in the browser with no installation (the map needs an internet connection)
- **Power BI:** home page, navigation buttons and information guides
 
The two dashboards may show different yearly figures because they use different dates. See the [details](docs/kpis.md#diferenças-em-relação-ao-power-bi).
 
### 💼 Value delivered and business gains
 
| Deliverable | Potential gain |
|---|---|
| Single-file web dashboard | Access with no license or installation |
| Period, country and item filters | Focused analysis |
| Documented business rules | Consistent reading of the metrics |
| Automated tests | Lower risk of calculation errors |
 
> **Note:** this is a study project. Gains are potential and have not been measured.
 
### 🛠️ Technologies used
 
| Technology | Purpose |
|---|---|
| Python, pandas, openpyxl | Reading and calculation |
| Plotly, HTML, CSS, JavaScript | Web dashboard |
| pytest | Testing |
| Power BI, M language, DAX | Dashboard |
| Excel | Data source |
 
### 🔗 Access
 
- [Power BI dashboard](https://app.powerbi.com/view?r=eyJrIjoiMWE4NzgzZjItN2NmMS00NzZhLWIwNWEtNzUyMTU2OTMwNWNmIiwidCI6ImNmNzJlMmJkLTdhMmItNDc4My1iZGViLTM5ZDU3YjA3Zjc2ZiIsImMiOjR9&embedImagePlaceholder=true)
- Web dashboard: download [docs/index.html](docs/index.html) and open it in your browser.
 
To build the dashboard and run the tests, from the project root:
 
```bash
pip install -r requirements.txt
python scripts/painel.py
python -m pytest
```
 
### 📚 Lessons learned
 
Daily experience with Power BI motivated a more refined design, to challenge the idea that the tool is just a "prettier" Excel.
 
[⬆️ Back to top](#topo)
