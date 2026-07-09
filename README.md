# Russomanno vs. Chalita: o que cada plano de governo realmente propõe

Em 2012, Celso Russomanno e Gabriel Chalita passaram meses liderando (ou perto disso)
as pesquisas para a Prefeitura de São Paulo — e os dois caíram fora já no primeiro
turno. Antes disso, cada um registrou um plano de governo oficial. Este projeto pega
os dois PDFs, lê linha por linha, e monta uma comparação de verdade entre eles: quem
fala de quê, quem é mais específico, e onde os dois planos realmente se cruzam.

## O problema

Planos de governo são chatos de comparar na prática. São PDFs longos, cada candidato
escreve do seu jeito, e ninguém — nem jornalista, nem eleitor — vai sentar e ler os
dois lado a lado prestando atenção em cada proposta. No caso do Russomanno e do
Chalita isso é ainda pior, porque os dois documentos nem seguem o mesmo formato: um é
uma lista numerada de 106 ações concretas divididas em 10 áreas; o outro é um texto
de 12 páginas com princípios e diretrizes gerais, sem nunca descer a um setor
específico. Comparar "no olho" dois documentos assim tende a virar impressão vaga —
"um parece mais concreto que o outro" — sem nada que sustente essa impressão.

Este projeto troca a impressão vaga por números e por texto original, lado a lado.

## O que tem aqui

Duas formas de ver a mesma análise, alimentadas pelos mesmos dados:

- **Um dashboard interativo** (`dashboard/app.py`, feito em Streamlit) — para explorar
  a comparação por conta própria, tema por tema.
- **Um notebook narrativo** (`notebooks/analise_comparativa.ipynb`) — para ler a
  análise como um texto corrido, com o raciocínio explicado passo a passo.

Não são duas análises diferentes. Os dois leem os mesmos dados extraídos dos PDFs e
rodam o mesmo processamento — só a forma de apresentar muda.

## Como funciona

O ponto de partida foi ler os dois PDFs originais (estão em `propostas/`) e transformar
cada proposta, princípio ou diretriz num registro estruturado: qual tema ele aborda
(educação, segurança, meio ambiente...), que tipo de afirmação é (proposta
operacional, princípio, objetivo ou diretriz — isso vem direto da própria estrutura
de cada documento) e o quanto ele é concreto, numa escala de 1 a 3.

Essa nota de concretude segue um critério bem específico, não é "achismo": nível 3 é
quando a proposta nomeia algo novo a ser criado, tem uma meta numérica, ou age sobre
um instrumento legal já existente e nomeado (por exemplo, "atualizar o Plano
Diretor"). Nível 2 é um verbo genérico aplicado a um objeto genérico — "fortalecer a
rede de saúde mental", por exemplo. Nível 1 é uma frase de valor sem ação nenhuma por
trás, tipo "Governo da Verdade".

A partir daí, o processamento segue o padrão **MapReduce**: cada registro é etiquetado
(map), os registros com a mesma etiqueta são agrupados (shuffle), e cada grupo é
resumido a um número (reduce). Isso roda em três frentes independentes — quanto cada
candidato fala de cada tema, qual a distribuição de concretude de cada um, e em quais
pontos os dois planos realmente se tocam — e são essas três frentes que estruturam
tanto o dashboard quanto o notebook.

Vale contar uma parte do processo que não é só detalhe técnico: a primeira versão da
nota de concretude tinha um viés real. O documento do Russomanno, por ser uma lista
numerada de ações curtas, "parecia" mais concreto item a item, mesmo quando o
conteúdo não era mais específico do que uma diretriz do Chalita. Uma auditoria
comparando itens equivalentes dos dois lados confirmou isso — o exemplo mais claro é
que "informatizar todo o sistema de educação municipal" (Russomanno) tinha nota 3,
enquanto "modernizar, informatizar e interligar a gestão pública municipal"
(Chalita) — praticamente a mesma frase — tinha nota 2. A régua foi reescrita com
critérios explícitos e reaplicada aos 130 itens dos dois candidatos: 11 itens do
Russomanno caíram de nota, 5 do Chalita subiram. A diferença entre os dois encolheu,
mas não sumiu.

## O que a análise encontrou

- O plano do **Russomanno** tem 106 propostas operacionais, com concretude média de
  **2.66 em 3** — a maioria nomeia uma ação, um programa ou uma meta específica.
- O plano do **Chalita** tem 24 unidades entre princípios, objetivos e diretrizes, com
  concretude média de **1.96 em 3** — a maior parte fica em diretrizes gerais, mas uma
  fração real (5 de 24) chega a nomear instrumentos concretos, como o Plano Diretor ou
  a Emenda 30 da Lei Orgânica.
- Em **6 dos 10 setores comparáveis** — educação, saúde, transporte, meio ambiente,
  cultura/esporte e segurança — o Chalita simplesmente não tem nenhuma proposta
  específica registrada. Não é que o dado esteja faltando: o documento dele
  genuinamente não entra nesses assuntos fora da introdução.
- Os dois planos só se encontram de fato em **4 pontos**: valorização do
  funcionalismo público, informatização da gestão, fortalecimento das subprefeituras
  e revitalização do centro. Fora isso, praticamente não há sobreposição de conteúdo
  entre os dois.

Todos esses números — e o raciocínio por trás de cada um — estão detalhados no
dashboard e no notebook. O resultado real da eleição fica de fora de propósito: a
ideia aqui é comparar os planos como documentos, não julgar quem "ganhou" o debate.

## Como rodar

O projeto usa um ambiente virtual Python (`.venv`), não o Python do sistema.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Para abrir o dashboard:

```bash
streamlit run dashboard/app.py
```

Para rodar o notebook do início ao fim (regenerando os gráficos e os números):

```bash
jupyter nbconvert --to notebook --execute --inplace notebooks/analise_comparativa.ipynb
```

## Estrutura do projeto

- `propostas/` — os dois PDFs originais dos planos de governo.
- `dashboard/` — o pipeline de dados (`data.py`, `mapreduce.py`), os gráficos
  (`charts.py`) e o app Streamlit (`app.py`). É daqui que o notebook também importa
  tudo — não há lógica duplicada entre os dois.
- `notebooks/` — a versão narrativa da mesma análise.

## Sobre os limites disso tudo

Cada proposta foi lida e classificada por uma pessoa, não por um algoritmo de
processamento de linguagem. Isso quer dizer que outro leitor, aplicando o mesmo
critério, poderia classificar um item ou outro de um jeito ligeiramente diferente. O
dashboard é transparente sobre isso — a aba "Metodologia" explica o critério usado em
detalhe e conta a história completa da reauditoria, com os números de antes e depois.
