import streamlit as st
import pandas as pd
from pandasql import sqldf
import plotly.express as px

# Layout = centered or wide or None
st.set_page_config(layout="centered")
df = pd.read_csv("smartprix_smartphones_april_2026.csv")

st.title("Como escolher seu modelo de celular ideal?")
st.subheader("Analisando um projeto de análise dados do zero.")

# Badges para referência
st.markdown(""":yellow-badge[:material/deployed_code: Python / Streamlit] 
:green-badge[:material/data_exploration: EDA (Análise Exploratória de Dados)]
:blue-badge[:material/database: SQL]
:gray-badge[:material/language: Português]
""")

st.text("")
st.text("O objetivo deste projeto é de entender tendências e padrões na venda de celulares no ano de 2026. Iremos analisar tendências de marcas, preços, custo-benefício, especificações de modelos, entre outros aspectos, para entender o que as fabricantes de celulares estão oferecendo como opção aos clientes e o que pode ou não compensar para eles de modo geral.")
st.text("Após cada gráfico ou informação demonstrada, teremos alguns diálogos destacados para fornecer conclusões parciais de cada seção sendo apresentada, para uma maior clareza na linha de raciocínio utilizada ao decorrer da análise. Essas conclusões parciais serão apresentadas em caixas conforme demonstrado abaixo:")
st.space("xsmall")
st.info('Mini Análise', icon="ℹ")
container = st.container(border=True)
container.write("Esta é uma mensagem de exemplo.")

st.text("")
st.write("Todos os trechos da análise também terão seus códigos explicitamente demonstrados. Além disto, neste projeto utilizaremos o :blue-background[pandasql] para uma abordagem que simula o uso de SQL com queries em um banco de dados real.")

# Sobre o dataset
st.divider()
st.write(f"""### Sobre o dataset
O autor do dataset é um CSE Student at Hajee Mohammad Danesh Science and Technology University (HSTU). Você pode verificar o dataset pelo seu link de origem no 
[Kaggle](https://www.kaggle.com/datasets/showmik121/smartphones-dataset-2026-1000-devices).\n
O autor também explica de onde vem sua fonte de dados:
> The data was collected via web scraping from Smartprix, a leading smartphone comparison platform. Dynamic content was extracted using tools like Selenium and BeautifulSoup to ensure up-to-date and accurate information.

""")
st.text("")
st.text("Feitas as apresentações, vamos primeiramente ter uma prévia de como estão os elementos da tabela.")
st.dataframe(df.head(10), hide_index=False)

st.text("")
st.markdown("""Agora, vamos verificar algumas informações importantes sobre algumas das colunas:""")

st.markdown("""
| Coluna(s) | Significado |
| --------- | --------- |
| vfm_score / vfm_label | Sigla de Value-for-Money, do inglês. |
| price | O preço dos produtos está em rupias indianas (1 real =~ 18,91 rupias). |
| price_category | Qualidade do produto (por preço). Categorizado em: Budget, Mid-Range, Premium e Flaship. |
""")

st.text("")
st.text("")
st.write("Vamos também verificar algumas informações sobre os tipos de dados da tabela:")
with st.echo():
    df.dtypes

st.text("")
st.text("")
st.write("E também sobre os dados da tabela:")
with st.echo():
    describe = df.describe()
    describe


st.text("")
st.text("")
st.write("Vamos também verificar o tamanho dos dados da tabela:")
with st.echo():
    df.shape



# Primeiros ajustes
st.divider()
st.write(f"""### Realizando os primeiros ajustes
Agora é a hora de começar a tratar os dados, apesar deste dataset num geral aparentar ter os dados bem tratados.\n
Em primeiro lugar, vamos transformar o preço dos produtos em real, para termos uma dimensão melhor do custo dos produtos.""")
st.warning('**Atenção!** Tenha em mente que os preços convertidos em real não correspondem aos preços dos produtos vendidos no Brasil!', icon="⚠️")
with st.echo():
    df["price"] = df["price"] / 18.91
    df

st.space()
st.text('Ao verificar o dataframe por completo, podemos também perceber um erro: um dos produtos está com a marca "samaung" ao invés de "samsung". Vamos ajustar isso:')

with st.echo():
    # Não utilizamos a letra S para manter os trechos em que elas são maiúsculas e minúsculas.
    df['brand_name'] = df['brand_name'].str.replace('amaung', 'amsung', regex=False)
    df['model'] = df['model'].str.replace('amaung', 'amsung', regex=False)
    df


# Primeiros gráficos
st.divider()
st.write(f"""### Elaborando as primeiras informações gerais""")
st.text("Vamos começar entendendo um pouco o panorama geral dos dados. Faremos isso analisando primeiro a gama de preços disponíveis por modelos de celulares:")



# Proporção de produtos por preços
with st.echo():
    query = """SELECT price, COUNT(model)
    FROM df
    GROUP BY price
    ORDER BY COUNT(model) DESC"""
    result = sqldf(query, locals())
    fig = px.histogram(result, y='COUNT(model)', x='price', nbins=30,
    labels={"price": "Preço (reais)", "COUNT(model)": "Qtde Modelos"},
    title="Proporção de produtos por preços")
    fig.update_layout(bargap=0.2, yaxis_title_text="Qtde Modelos")
    fig.update_xaxes(showgrid=True, minor_griddash="dot")
    fig

st.info('Mini Análise', icon="ℹ")
container = st.container(border=True)
container.write("Podemos perceber que a grande maioria dos produtos está abaixo dos R$2000. Ainda assim, a maior quantidade da faixa desses produtos está acima dos 1000 reais.")
st.space(size="medium")


# Marcas com maior número de modelos de celulares
st.write("Agora iremos comparar a quantidade de modelos por marca. Já que entendemos quais são os valores mais predominanetes de smartphones, entender quais são as principais marcas podem fazer com que uma relação entre esses dados possa ser traçada.")
with st.echo():
    query = """SELECT brand_name, COUNT(brand_name)
    FROM df
    GROUP BY brand_name
    ORDER BY COUNT(brand_name) DESC
    LIMIT 15"""
    result = sqldf(query, locals())
    fig = px.bar(result, y='COUNT(brand_name)', x='brand_name',
    labels={"COUNT(brand_name)": "Qtde Modelos", "brand_name": "Marca"},
    title='Marcas com maior número de modelos de celulares')
    fig

st.info('Mini Análise', icon="ℹ")
container = st.container(border=True)
container.write("Algumas marcas dominam a quantidade de produtos do mercado, sendo as 3 principais a Vivo, Samsung e Realme. Fora do pelotão principal, entretanto, pode-se dizer que há uma competitividade de mercado bem equiparável ao restante das marcas.")
st.space(size="medium")


st.write("A comparação agora é em relação as categorias de modelos de celulares. Elas vão de budget (a mais simples, barata) até a flagship (a que representa a bandeira da marca, os produtos mais caros).")
with st.echo():
    query = """SELECT price_category, COUNT(price_category)
    FROM df
    GROUP BY price_category
    ORDER BY COUNT(price_category) DESC"""
    result = sqldf(query, locals())
    fig = px.pie(result, values='COUNT(price_category)', names='price_category', 
    labels={"COUNT(price_category)": "Qtde Modelos", "price_category": "Categoria"},
    title='Marcas com maior número de modelos de celulares')
    fig.update_traces(textposition='inside', textinfo='percent+label')
    fig

st.info('Mini Análise', icon="ℹ")
container = st.container(border=True)
container.write("O maior número de celulares disponível pertence a categoria de preços medianos. Por outro lado, os produtos mais caros (flagship) são os menos presentes dentre as opções de escolha.")
st.space(size="medium")

st.write("Não só iremos nos atrelar ao preço dos produtos, como também na qualidade de suas especificações. Isso pode nos dar uma noção prévia de coerência entre os preços praticados e performance fornecida ao cliente.")
with st.echo():
    query = """SELECT vfm_label, COUNT(vfm_label)
    FROM df
    GROUP BY vfm_label
    ORDER BY COUNT(vfm_label) DESC"""
    result = sqldf(query, locals())
    fig = px.pie(result, values='COUNT(vfm_label)', names='vfm_label', 
    labels={"COUNT(vfm_label)": "Qtde Modelos", "vfm_label": "Categoria"},
    title='Modelos de celular por categoria VFM')
    fig.update_traces(hole=.5)
    fig

st.info('Mini Análise', icon="ℹ")
container = st.container(border=True)
container.write("Os produtos de preços medianos são predominantes entre os disponíveis no mercado. Se destaca o fato, entretanto, de serem raros os produtos com a melhor performance possível, considerando que a proporção de produtos da categoria flaship (conforme visto no gráfico anterior) é muito maior.")
st.space(size="medium")

# Comparando dados entre três fatores
st.divider()
st.write(f"""### Comparando dados entre três fatores""")
st.text("Iremos começar tendo uma noção melhor da relação entre os benchmarks, o preço dos produtos e o tipo de categoria deles. \n\nOs preços oferecidos no mercado fazem sentido?")

with st.echo():
    fig = px.scatter(df, x='price', y='spec_score', color='price_category', hover_data="model",
    labels={"price": "Preço (reais)", "spec_score": "Pontuação de Benchmark", "price_category": "Categoria", "model": "Modelo"},
    title="Comparativo de preços por benchmark e categoria")
    fig.update_layout(yaxis=dict(range=[0, 105]), xaxis=dict(range=[0,27000]))
    fig.update_yaxes(rangemode="tozero")
    fig.update_xaxes(rangemode="tozero")
    fig

st.info('Mini Análise', icon="ℹ")
container = st.container(border=True)
container.write("De modo geral, os preços disponíveis no mercado fazem sentido com suas características. Nota-se entretanto, dois aspectos:\n\n- Há alguns outliers na variável do preço, e com valores muito abusivos comparado aos demais produtos a venda;\n- Há alguns produtos das categorias mid-range e premium que possuem um benchmark abaixo dos demais da mesma categoria. Iremos averiguar isso nos próximos gráficos.")
st.space(size="medium")




st.text("Faremos agora este mesmo paralelo com as marcas disponíveis. Alguma delas acaba destoando das demais no preço ou qualidade dos produtos?")
with st.echo():
    fig = px.scatter(df, x='price', y='spec_score', color='brand_name', hover_data="model",
    labels={"price": "Preço (reais)", "spec_score": "Pontuação de Benchmark", "brand_name": "Nome da Marca"},
    title="Comparativo de preços por benchmark e marca")
    fig.update_layout(yaxis=dict(range=[0, 105]), xaxis=dict(range=[0,27000]))
    fig.update_yaxes(rangemode="tozero")
    fig.update_xaxes(rangemode="tozero")
    fig

st.info('Mini Análise', icon="ℹ")
container = st.container(border=True)
container.write('Num geral, vemos os preços de produtos e suas especificações bem distribuídas entre as marcas, o que pode indicar que o consumidor está em boas mãos independente do fabricante. Duas marcas específicas porém, acabaram se destacando dentro desse contexto:\n- **Samsung:** se destaca na parte superior do gráfico, indicando que possuem uma maior qualidade de benchmark, porém fazendo com que o preço de seus produtos seja maior (notavelmente, as linhas Galaxy Z e Galaxy S26);\n- **Apple**: se destaca negativamente: seus produtos são mais caros que os das outras marcas. Juntando isso aos pontos do gráfico anterior, podemos concluir também que esses produtos são mais caros comparados aos produtos de mesma categoria, então não há uma "vantagem" de pagar mais caro por um celular, como ocorre com os produtos da Samsung.')
st.space(size="medium")


st.write('Agora iremos comparar alguns parâmetros por sistema operacional. Como as versões são lançadas sequencialmente, será possível verificar algumas variações ao longo do tempo.\n\nEntre algumas das perguntas que podemos solucionar, estão: "Os produtos da Apple estão piorando ou não comparando ao das demais marcas?" "Essa diferença de preço sempre aconteceu ou alguma versão de sistema operacional foi impactante para tal?"\n\n Começaremos isso com o sistema opearcional Android:')
with st.echo():
    filtro = df["os"].str.contains("Android")
    fig = px.scatter(df[filtro], y='spec_score', x='price', color='os', hover_data="model",
    labels={"price": "Preço (reais)", "brand_name": "Marca", "price_category": "Categoria", "model": "Modelo"},
    title="Comparativo de preços por benchmark e sistema operacional (Android)")
    fig.update_layout(yaxis=dict(range=[0, 105]), xaxis=dict(range=[0,27000]))
    fig.update_yaxes(rangemode="tozero")
    fig.update_xaxes(rangemode="tozero")
    fig

st.info('Mini Análise', icon="ℹ")
container = st.container(border=True)
container.write("Aqui, três sistemas operacionais Android se destacam:\n- **Android 15**: Se destaca positivamente por possuir uma ótima relação custo-benefício, já que possui diversos produtos que possuem especificações maiores que as demais versões baseados em seu preço. Entretanto, isso não se aplica a todos os modelos de Android 15, porque há também diversos deles com especificações ruins (apesar de não serem caros). A sugestão é de cautela na hora de escolher um produto com esta versão.\n- **Android 16:** possui um perfil parecido com o do Android 15, com a diferença da base de produtos ser um pouco melhor em especificações. Os melhores produtos, porém, possuem especificações relativamente melhores que o Android 15. Mais recomendado que Android 15, porém ainda com cautela referente aos modelos.\n - **Android 17:** possuem um preço geral mais alto que os dois outros sistemas operacionais, porém possui especificações muito mais consistentes quando comparado aos demais. Caso o custo não seja um problema, é o modelo recomendado.")
st.space(size="medium")

st.write("Por fim, faremos o mesmo procedimento para o sistema operacional iOS.")
with st.echo():
    filtro = df["os"].str.contains("iOS")
    fig = px.scatter(df[filtro], y='spec_score', x='price', color='os', hover_data="model",
    labels={"price": "Preço (reais)", "brand_name": "Marca", "price_category": "Categoria", "model": "Modelo"},
    title="Comparativo de preços por benchmark e sistema operacional (iOS)")
    fig.update_layout(yaxis=dict(range=[0, 105]), xaxis=dict(range=[0,27000]))
    fig.update_yaxes(rangemode="tozero")
    fig.update_xaxes(rangemode="tozero")
    fig

st.info('Mini Análise', icon="ℹ")
container = st.container(border=True)
container.write("Pode-se perceber que nenhum modelo de iOS possui uma qualidade de especificação maior que 85. Porém, é possível afirmar que o iOS v18 (iPHone 16) e iOS v26 (iPhone 17) são os que se destacam, por serem os sistemas operacionais que aparecem com maior qualidade com consistência. O iOS v18 possui uma pontuação menor quando comparado com o anterior, porém possui uma margem de preços muito mais consistente.")
st.space(size="medium")


# with st.echo():
    # fig = px.scatter(df, y='vfm_score', x='price', color='os', hover_data="model",
    # labels={"price": "Preço (reais)", "brand_name": "Marca", "price_category": "Categoria", "model": "Modelo"},
    # title="Comparativo de categorias e preços por marca")
    # fig

st.divider()
st.write(f"""### Informações adicionais e Conclusão""")
st.text("Há muitos pontos importantes a se considerar antes de tomar uma conclusão final sobre modelos e aparelhos: uma muito importante tem relação com os aparelhos da Apple. \n\nApesar de, a princípio, a relação custo-benefício não ser vantajosa para o consumidor, este sistema operacional possui uma série de funcionalidades e especificações de hardware que se restringem somente a ele. De modo geral, o sistema opearcional iOS possui um ecosistema próprio muito bem integrado com funcionalidades de segurança (Face ID, Touch ID), lojas de aplicativo e serviços multimídio (como App Story e iTunes), armazenamento em nuvem (iCloud), entre outros.\n\nIsso não quer dizer que o sistema operacional Android não tenha essas funcionalidades, mas sim que elas são menos convenientes para seus consumidores (tendo que, por exemplo, baixar vários aplicativos para suprir uma funcionalidade que já vem instalada no outro sistema).")

st.space(size="medium")
st.warning('Conclusão Geral', icon="ℹ")
container = st.container(border=True)
container.write("Considerando as preferências de marcas e sistemas operacionais que um cliente tem, pode-se afirmar que a distribuição dos produtos no mercado é, de modo geral, saudável: há muitas opções de escolhas com preços regulares e consistentes com suas especificações e qualidades.\nDito isso, há três vertentes principais as quais podemos concluir:\n- Clientes que desejam uma ótima qualidade sem precisar se preocupar com a escolha específica de um modelo de celular tem como recomendação aparelhos com o **Android 17**, sendo os modelos da **Samsung (linhas Galaxy Z e Galaxy S26)** recomendado para os que estão dispostos a pagar mais por seus celulares;\n - É recomendado aos clientes que estão dispostos a analisar com mais cautela a relação custo-benefício de seu smartphone os modelos **Android 15** e **Android 16**;\n - Para os clientes que se preocupam com um ecossistema de fácil acesso e manutenção, é recomendado o sistema operacional iOS. Dentro desse sistema, se destacam o **iOS v18 (iPHone 16)** e **iOS v26 (iPhone 17)**, a depender do quando pretende-se gastar em um celular.")
st.space(size="medium")
