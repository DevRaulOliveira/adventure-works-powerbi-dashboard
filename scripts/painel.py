"""Gera outputs/painel_vendas.html, com filtros que funcionam no navegador.

Datas usadas:
- data de faturamento: receita, custo, pedidos, ticket médio, mapa e curva ABC;
- data do pedido: tempo até o envio e taxa de recompra.
"""

import json

import pandas as pd
from plotly.offline import get_plotlyjs

from caminhos import RAIZ
from indicadores import LIMITE_A, LIMITE_B, carregar_pedidos

SAIDA = RAIZ / "docs" / "index.html"


def montar_dados(df):
    """Só o necessário para os filtros. Clientes viram números sequenciais."""
    if df["pedido"].duplicated().any():
        raise ValueError("O painel espera uma linha por pedido.")
    item, itens = pd.factorize(df["id_item"], sort=True)
    pais, paises = pd.factorize(df["pais"], sort=True)
    cliente, _ = pd.factorize(df["id_cliente"])

    def ano_mes(coluna):
        return (df[coluna].dt.year * 100 + df[coluna].dt.month).tolist()

    linhas = zip(
        item.tolist(), cliente.tolist(), pais.tolist(),
        ano_mes("data_pedido"), ano_mes("data_faturamento"),
        df["receita_liquida"].tolist(),
        df["custo_total"].tolist(),
        df["lead_time"].tolist(),
        df["data_faturamento"].dt.day.tolist(),
    )
    return {
        "itens": itens.tolist(),
        "paises": paises.tolist(),
        "linhas": list(linhas),
        "limiteA": LIMITE_A,
        "limiteB": LIMITE_B,
    }


def gerar_html(df):
    dados = json.dumps(montar_dados(df), separators=(",", ":")).replace("</", "<\\/")
    return (
        MODELO.replace("__CSS__", CSS)
        .replace("__PLOTLY__", get_plotlyjs())
        .replace("__DADOS__", dados)
    )


def main():
    SAIDA.parent.mkdir(exist_ok=True)
    SAIDA.write_text(gerar_html(carregar_pedidos()), encoding="utf-8")
    print(f"Painel gerado em {SAIDA}")


JS = r"""
const D = __DADOS__;
const $ = id => document.getElementById(id);
const ISO = {"Argentina":"ARG","Brasil":"BRA","Chile":"CHL","Colômbia":"COL"};
const MESES = ["Janeiro","Fevereiro","Março","Abril","Maio","Junho","Julho","Agosto","Setembro","Outubro","Novembro","Dezembro"];
const ROXO="#9F3DFF", ESCURO="#6A1B9A", CINZA="#A8A8AE", TINTA="#1F1B2E";
const num = (v,c=0) => v.toLocaleString("pt-BR",{minimumFractionDigits:c,maximumFractionDigits:c});
const compacto = v => v>=1e6 ? "R$ "+num(v/1e6,2)+" Mi" : v>=1e4 ? "R$ "+num(v/1e3,1)+" mil" : "R$ "+num(v,2);
const soma = (l,i) => l.reduce((s,r)=>s+r[i],0);

const anos = [...new Set(D.linhas.flatMap(r=>[r[3],r[4]]).map(v=>Math.floor(v/100)))].sort();
anos.forEach(a=>$("ano").add(new Option(a,a)));
MESES.forEach((m,i)=>$("mes").add(new Option(m,i+1)));
D.paises.forEach((p,i)=>$("pais").add(new Option(p,i)));
D.itens.forEach(c=>$("lista").appendChild(new Option(c,c)));

function filtrar(){
  const ano=+$("ano").value, mes=+$("mes").value, pais=$("pais").value, txt=$("item").value.trim().toUpperCase();
  const base = D.linhas.filter(r => (pais===""||r[2]===+pais) && (!txt||D.itens[r[0]].includes(txt)));
  const no = i => base.filter(r => (!ano||Math.floor(r[i]/100)===ano) && (!mes||r[i]%100===mes));
  return {fat:no(4), ped:no(3)};
}
function agrupar(l,chave){
  const m=new Map();
  l.forEach(r=>{const k=chave(r), g=m.get(k)||{r:0,c:0,n:0}; g.r+=r[5]; g.c+=r[6]; g.n++; m.set(k,g);});
  return m;
}
function abc(fat){
  const v=[...agrupar(fat,r=>r[0]).values()].map(g=>g.r).sort((a,b)=>b-a);
  const total=v.reduce((a,b)=>a+b,0), pct=[0,0,0], qtd=[0,0,0]; let ac=0;
  v.forEach(x=>{ac+=x; const p=ac/total*100, k=p<=D.limiteA+1e-9?0:p<=D.limiteB+1e-9?1:2; pct[k]+=x/total*100; qtd[k]++;});
  return {pct,qtd};
}
function recompra(ped){
  const m=new Map(); ped.forEach(r=>m.set(r[1],(m.get(r[1])||0)+1));
  return [...m.values()].filter(n=>n>1).length/m.size*100;
}
function layout(titulo,extra){
  return Object.assign({title:{text:titulo,x:0.02,xanchor:"left",font:{size:17}},paper_bgcolor:"rgba(0,0,0,0)",plot_bgcolor:"rgba(0,0,0,0)",
    font:{family:"Segoe UI, system-ui, sans-serif",color:TINTA},separators:",.",margin:{l:70,r:20,t:90,b:40},
    legend:{orientation:"h",y:1.1,x:0},hoverlabel:{bgcolor:"#2E0A4F",font:{color:"#fff"}}},extra);
}
const eixoX={type:"category",automargin:true}, eixoY={gridcolor:"rgba(60,40,90,.10)",automargin:true,rangemode:"tozero"};
const desenhar=(id,t,l)=>Plotly.react(id,t,l,{responsive:true});

function atualizar(){
  const {fat,ped}=filtrar(), n=fat.length, receita=soma(fat,5);
  $("vazio").hidden = n>0 || ped.length>0;
  $("receita").textContent = n?compacto(receita):"—";
  $("custo").textContent = n?compacto(soma(fat,6)):"—";
  $("pedidos").textContent = num(n);
  $("lead").textContent = ped.length?num(soma(ped,7)/ped.length,1):"—";
  $("ticket").textContent = n?"R$ "+num(receita/n,2):"—";
  $("recompra").textContent = ped.length?num(recompra(ped),2)+"%":"—";

  const porAno=[...agrupar(fat,r=>Math.floor(r[4]/100))].sort((a,b)=>a[0]-b[0]);
  const x=porAno.map(e=>e[0]);
  desenhar("anual",[
    {type:"bar",name:"Receita líquida",x,y:porAno.map(e=>e[1].r),marker:{color:ESCURO,cornerradius:4},text:porAno.map(e=>num(e[1].r/1000)+"k"),textposition:"outside",textangle:0,cliponaxis:false,hovertemplate:"R$ %{y:,.2f}"},
    {type:"bar",name:"Custo total",x,y:porAno.map(e=>e[1].c),marker:{color:CINZA,cornerradius:4},hovertemplate:"R$ %{y:,.2f}"}],
    layout("Receita e custo por ano",{hovermode:"x unified",xaxis:{...eixoX},yaxis:{...eixoY,tickprefix:"R$ "}}));
  desenhar("qtd",[{type:"bar",x,y:porAno.map(e=>e[1].n),text:porAno.map(e=>num(e[1].n)),textposition:"outside",cliponaxis:false,
    marker:{color:ROXO},hovertemplate:"%{x}: %{y} pedidos<extra></extra>"}],
    layout("Pedidos por ano",{xaxis:{...eixoX},yaxis:{...eixoY}}));

  // Ano e mês escolhidos: um ponto por dia. Caso contrário: um ponto por mês.
  const anoSel=+$("ano").value, mesSel=+$("mes").value, diario=!!(anoSel&&mesSel);
  const dd=v=>String(v).padStart(2,"0");
  const m=agrupar(fat, diario ? r=>r[8] : r=>r[4]);
  const chaves=[...m.keys()].sort((a,b)=>a-b);
  let eixo=[];
  if(n && diario){ const dias=new Date(anoSel,mesSel,0).getDate(); for(let d=1; d<=dias; d++) eixo.push(d); }
  else if(n && mesSel){ eixo=chaves; }
  else if(n){ for(let k=chaves[0]; k<=chaves[chaves.length-1]; k = k%100===12 ? k+89 : k+1) eixo.push(k); }
  const rotulos=eixo.map(k=>diario ? dd(k)+"/"+dd(mesSel) : dd(k%100)+"/"+Math.floor(k/100));
  desenhar("mensal",[["Receita líquida","r",ESCURO],["Custo total","c","#77777F"]].map(([nome,c,cor],i)=>(
    {type:"scatter",mode:eixo.length>36?"lines":"lines+markers",name:nome,x:rotulos,y:eixo.map(k=>m.get(k)?.[c]||0),line:{color:cor,width:2},
     fill:i?"none":"tozeroy",fillcolor:"rgba(159,61,255,.13)",hovertemplate:"%{x}: R$ %{y:,.2f}"})),
    layout(diario ? "Receita e custo por dia ("+dd(mesSel)+"/"+anoSel+")" : "Receita e custo por mês",
      {xaxis:{type:"category",automargin:true,nticks:16},yaxis:{...eixoY,tickprefix:"R$ "}}));

  const porPais=[...agrupar(fat,r=>D.paises[r[2]])];
  desenhar("mapa",[{type:"choropleth",locations:porPais.map(e=>ISO[e[0]]),text:porPais.map(e=>e[0]),z:porPais.map(e=>e[1].r),
    zmin:0,zmax:Math.max(1,...porPais.map(e=>e[1].r)),colorscale:[[0,"#F1DCFF"],[0.5,ROXO],[1,"#2E003E"]],marker:{line:{color:"#fff",width:0.8}},
    colorbar:{title:{text:"R$"},thickness:12,outlinewidth:0},hovertemplate:"%{text}: R$ %{z:,.2f}<extra></extra>"}],
    layout("Receita líquida por país",{margin:{l:10,r:10,t:60,b:10},geo:{scope:"south america",showcountries:true,countrycolor:"#fff",
      showland:true,landcolor:"#C9C9CE",bgcolor:"rgba(0,0,0,0)",showframe:false,showcoastlines:false}}));

  const c=abc(fat);
  desenhar("abc",[{type:"bar",x:["A","B","C"],y:n?c.pct:[],text:c.pct.map((p,i)=>num(p,1)+"% ("+c.qtd[i]+" itens)"),textposition:"outside",
    cliponaxis:false,marker:{color:ESCURO},hovertemplate:"Classe %{x}: %{text}<extra></extra>"}],
    layout("Curva ABC: participação na receita",{xaxis:{...eixoX},yaxis:{...eixoY,ticksuffix:"%",range:[0,108]}}));
}
["ano","mes","pais"].forEach(i=>$(i).addEventListener("change",atualizar));
$("item").addEventListener("input",atualizar);
$("limpar").addEventListener("click",()=>{["ano","mes","pais","item"].forEach(i=>$(i).value="");atualizar();});
atualizar();
"""

def _cartao(id_, titulo, data):
    return f'<div class="cartao"><span>{titulo}</span><strong id="{id_}"></strong><small>por data {data}</small></div>'


CSS = """<style>
 :root{--roxo:#9F3DFF;--azul:rgba(112,187,255,.6);--fundo:#E5E5E5;--tinta:#1F1B2E}
 *{box-sizing:border-box}
 body{margin:0;padding:20px;background:var(--fundo);color:var(--tinta);font-family:"Segoe UI",system-ui,sans-serif}
 main{max-width:1440px;margin:auto}
 .topo{position:relative;overflow:hidden;display:flex;align-items:center;gap:16px;padding:18px 24px;margin-bottom:16px;border-radius:18px;color:#fff;
   background:linear-gradient(115deg,#7A22D6,#9F3DFF 60%,#8F35F0);box-shadow:0 10px 28px rgba(159,61,255,.28),inset 0 1px 0 rgba(255,255,255,.35)}
 .topo::after{content:"";position:absolute;top:0;bottom:0;width:180px;left:-220px;transform:skewX(-20deg);
   background:linear-gradient(90deg,transparent,rgba(255,255,255,.22),transparent);animation:brilho 1.8s ease .4s 1 forwards}
 @keyframes brilho{to{left:110%}}
 .topo svg{flex:none}
 h1{margin:0;font-size:clamp(1.25rem,2.6vw,1.9rem);letter-spacing:.01em}
 .cartoes{display:grid;grid-template-columns:repeat(6,1fr);gap:14px;margin-bottom:16px}
 .cartao{position:relative;padding:18px 16px 18px 20px;border-radius:16px;overflow:hidden;box-shadow:0 6px 16px rgba(45,15,80,.12),inset 0 1px 0 rgba(255,255,255,.45);transition:transform .2s,box-shadow .2s}
 .cartao::before{content:"";position:absolute;left:0;top:0;bottom:0;width:5px;background:#5B3A8E}
 .cartao:nth-child(-n+3){color:#fff;background:linear-gradient(145deg,#A84CFF,#8E30EC)}
 .cartao:nth-child(n+4){background:linear-gradient(145deg,rgba(255,255,255,.35),transparent 55%),var(--azul)}
 .cartao:hover{transform:translateY(-3px);box-shadow:0 12px 26px rgba(159,61,255,.30),inset 0 1px 0 rgba(255,255,255,.55)}
 .cartao span{display:block;font-size:.95rem;margin-bottom:6px}
 .cartao strong{font-size:clamp(1.4rem,2vw,1.9rem);white-space:nowrap}
 .graficos{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}
 .grafico{min-width:0;padding:12px;border-radius:16px;border:1px solid rgba(159,61,255,.55);
   background:linear-gradient(160deg,#F4F3F8,#E3E6EC);box-shadow:0 8px 22px rgba(45,15,80,.09),inset 0 1px 0 #fff}
 .grafico.larga{grid-column:1/-1}
 .grafico>div{height:420px}
 footer{margin-top:14px;font-size:.85rem;color:#4A4658;text-align:center}
 @media(max-width:1100px){.cartoes{grid-template-columns:repeat(3,1fr)}.graficos{grid-template-columns:minmax(0,1fr)}}
 @media(max-width:560px){body{padding:10px}.cartoes{grid-template-columns:repeat(2,1fr)}}
 @media(prefers-reduced-motion:reduce){.topo::after{animation:none}.cartao{transition:none}.cartao:hover{transform:none}}
 .filtros{display:flex;flex-wrap:wrap;gap:12px;align-items:end;padding:14px 16px;margin-bottom:16px;border-radius:16px;background:linear-gradient(145deg,#A84CFF,#8E30EC);color:#fff}
 .filtros label{display:flex;flex-direction:column;gap:4px;font-size:.85rem;font-weight:600;flex:1 1 150px}
 .filtros select,.filtros input,.filtros button{font:inherit;padding:8px 10px;border-radius:10px;border:0;background:#fff;color:var(--tinta)}
 .filtros button{cursor:pointer;font-weight:600}
 .filtros :focus-visible{outline:3px solid #1F1B2E;outline-offset:2px}
 .cartao small{display:block;margin-top:4px;font-size:.72rem;opacity:.9}
 #vazio{padding:14px;margin-bottom:16px;border-radius:12px;background:#fff;border:1px solid #9F3DFF;text-align:center}
</style>"""

MODELO = (
    """<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Performance Comercial</title>
__CSS__
</head>
<body>
<main>
<header class="topo"><svg width="42" height="42" viewBox="0 0 42 42" aria-hidden="true" fill="none" stroke="#fff" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"><path d="M5 36h32M10 30v-8M20 30V17M30 30v-11M7 15l10-8 8 5 11-8"/></svg><h1>Performance Comercial &amp; KPI de Vendas</h1></header>
<section class="filtros" aria-label="Filtros">
<label>Ano<select id="ano"><option value="">Todos</option></select></label>
<label>Mês<select id="mes"><option value="">Todos</option></select></label>
<label>País<select id="pais"><option value="">Todos</option></select></label>
<label>Código do item<input id="item" list="lista" placeholder="Pesquisar"><datalist id="lista"></datalist></label>
<button id="limpar" type="button">Limpar filtros</button>
</section>
<div id="vazio" role="status" hidden>Sem dados para os filtros selecionados.</div>
<section class="cartoes">"""
    + _cartao("receita", "Receita líquida", "de faturamento")
    + _cartao("custo", "Custo total", "de faturamento")
    + _cartao("pedidos", "Pedidos", "de faturamento")
    + _cartao("lead", "Lead time médio (dias)", "do pedido")
    + _cartao("ticket", "Ticket médio", "de faturamento")
    + _cartao("recompra", "Taxa de recompra", "do pedido")
    + """</section>
<section class="graficos">
<div class="grafico"><div id="anual"></div></div>
<div class="grafico"><div id="qtd"></div></div>
<div class="grafico larga"><div id="mensal"></div></div>
<div class="grafico"><div id="mapa"></div></div>
<div class="grafico"><div id="abc"></div></div>
</section>
<footer>Gráficos usam a data de faturamento. Valores financeiros e de entrega são fictícios e servem apenas para demonstração.</footer>
</main>
<script>__PLOTLY__</script>
<script>""" + JS + """</script>
</body>
</html>
"""
)


if __name__ == "__main__":
    main()
