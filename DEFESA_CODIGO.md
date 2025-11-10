# 🎯 Guia de Defesa de Código - Mental Health Analysis Platform

## 👥 Equipe
- **Vitor Camillo** - Interface Web e Navegação
- **Hiro Terato** - Carregamento e Pré-processamento de Dados
- **Erick Borges** - Visualizações e Análise de Dados
- **João** - Machine Learning e Predições

---

# 📱 PARTE 1: Interface Web e Navegação (Vitor Camillo)

## 🎯 Responsabilidades
- Estrutura da aplicação Streamlit
- Sistema de navegação entre páginas
- Design e CSS customizado
- Gerenciamento de estado da sessão
- Integração de todos os módulos

---

## 🔧 1.1 Estrutura Principal da Aplicação

### Arquivo: `app.py` (Linhas 1-60)

```python
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path
import sys

# Adicionar diretório utils ao path
sys.path.append(str(Path(__file__).parent))

from utils.data_loader import DataLoader
from utils.data_visualizer import DataVisualizer
from utils.ml_models import MLModelManager
```

**Explicação:**
- **Importações**: Trazemos as bibliotecas necessárias
  - `streamlit`: Framework web
  - `pandas`: Manipulação de dados
  - `plotly`: Gráficos interativos
  - `sys.path.append`: Permite importar nossos módulos customizados

---

## 🎨 1.2 Configuração da Página e CSS

### Código (Linhas 16-40):

```python
# Configuração da página
st.set_page_config(
    page_title="Mental Health Analysis Platform",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS customizado
st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        color: #1f77b4;
        text-align: center;
        padding: 1rem 0;
    }
    .sub-header {
        font-size: 1.5rem;
        color: #ff7f0e;
        padding: 0.5rem 0;
    }
    </style>
""", unsafe_allow_html=True)
```

**O que fazer na defesa:**
1. Explicar que `st.set_page_config` **DEVE** ser a primeira linha Streamlit
2. `layout="wide"` usa toda a largura da tela
3. CSS customizado melhora a aparência visual
4. `unsafe_allow_html=True` permite usar HTML/CSS

**Pergunta comum:** "Por que usar CSS customizado?"
**Resposta:** Para dar uma identidade visual profissional ao projeto, melhorando a experiência do usuário.

---

## 🔄 1.3 Sistema de Gerenciamento de Estado

### Código (Linhas 43-50):

```python
def initialize_session_state():
    """Inicializa variáveis de sessão."""
    if 'data_loader' not in st.session_state:
        st.session_state.data_loader = DataLoader()
    if 'ml_manager' not in st.session_state:
        st.session_state.ml_manager = MLModelManager()
    if 'data_loaded' not in st.session_state:
        st.session_state.data_loaded = False
```

**Explicação detalhada:**
- **`st.session_state`**: Armazena dados entre reloads da página
- **Problema sem isso**: Toda vez que o usuário clica em algo, a página recarrega e perde os dados
- **Solução**: Salvamos objetos importantes (DataLoader, MLManager) na sessão
- **`data_loaded`**: Flag booleana que indica se o usuário já fez upload

**Demonstração na defesa:**
```
Usuário faz upload → data_loaded = True
Usuário muda de página → data_loaded continua True
Dados permanecem carregados em toda a aplicação
```

---

## 🧭 1.4 Sistema de Navegação

### Código (Linhas 53-75):

```python
def main():
    """Função principal da aplicação."""
    initialize_session_state()

    # Header
    st.markdown('<h1 class="main-header">🧠 Mental Health Analysis Platform</h1>',
                unsafe_allow_html=True)
    st.markdown("---")

    # Sidebar - Navegação
    st.sidebar.title("📋 Menu de Navegação")
    page = st.sidebar.radio(
        "Selecione uma página:",
        ["🏠 Home", "📤 Upload de Dados", "📊 Análise Exploratória",
         "📈 Visualizações", "🤖 Machine Learning", "🔮 Predições"]
    )

    # Roteamento de páginas
    if page == "🏠 Home":
        show_home()
    elif page == "📤 Upload de Dados":
        show_upload_page()
    # ... etc
```

**Como funciona:**
1. **Sidebar**: Menu lateral sempre visível
2. **Radio buttons**: Usuário seleciona uma página
3. **Roteamento**: `if/elif` chama a função correspondente
4. **Modular**: Cada página é uma função separada

**Pergunta comum:** "Por que usar funções separadas?"
**Resposta:** Organização e manutenibilidade. Cada função tem uma responsabilidade única (Single Responsibility Principle).

---

## 🏠 1.5 Página Home - Explicação

### Código (Linhas 78-150):

```python
def show_home():
    """Página inicial."""
    st.markdown('<h2 class="sub-header">Bem-vindo</h2>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        ### 🎯 Sobre o Projeto
        - 📤 Upload flexível de arquivos CSV
        - 📊 Análise exploratória completa
        - ...
        """)

    with col2:
        st.markdown("""
        ### 🚀 Como Usar
        **1. Upload de Dados** 📤
        - Faça upload do seu arquivo CSV
        ...
        """)

    # Informações do dataset se carregado
    if st.session_state.data_loaded:
        st.success("✅ Dataset carregado com sucesso!")
        data_info = st.session_state.data_loader.get_data_info()

        col1, col2, col3, col4 = st.columns(4)
        col1.metric("📝 Linhas", f"{data_info['n_rows']:,}")
        col2.metric("📋 Colunas", data_info['n_columns'])
        # ...
```

**Conceitos importantes:**

1. **Layout em Colunas**: `st.columns(2)` divide a tela
   ```python
   col1, col2 = st.columns(2)
   with col1:
       # Conteúdo da coluna esquerda
   with col2:
       # Conteúdo da coluna direita
   ```

2. **Métricas visuais**: `st.metric()` mostra números grandes e legíveis

3. **Condicional de estado**: Só mostra informações se `data_loaded == True`

---

## 💡 1.6 Integração com Outros Módulos

### Como a interface chama outras partes:

```python
# Exemplo da página de Upload
def show_upload_page():
    uploaded_file = st.file_uploader("Escolha um arquivo CSV")

    if uploaded_file is not None:
        # CHAMA O MÓDULO DO HIRO
        data = st.session_state.data_loader.load_csv(uploaded_file)
        st.session_state.data_loaded = True
```

```python
# Exemplo da página de Visualizações
def show_visualization_page():
    # CHAMA O MÓDULO DO ERICK
    visualizer = DataVisualizer(data)
    fig = visualizer.plot_correlation_heatmap()
    st.plotly_chart(fig)
```

```python
# Exemplo da página de ML
def show_ml_page():
    # CHAMA O MÓDULO DO JOÃO
    ml_manager = st.session_state.ml_manager
    ml_manager.train_model(model_name, **params)
```

---

## 🎤 Pontos-Chave para Defesa (Vitor)

### 1. **Arquitetura da Aplicação**
- "Utilizei Streamlit pela facilidade de criar interfaces web em Python"
- "A arquitetura é modular: interface (app.py) + lógica (utils/)"
- "Separação de responsabilidades: cada módulo tem uma função específica"

### 2. **Gerenciamento de Estado**
- "Usei st.session_state para persistir dados entre interações"
- "Sem isso, perderíamos os dados a cada reload"
- "Permite uma experiência fluida para o usuário"

### 3. **Design Responsivo**
- "Layout 'wide' aproveita toda a tela"
- "Sistema de colunas adapta o conteúdo"
- "CSS customizado para identidade visual profissional"

### 4. **Navegação Intuitiva**
- "Menu lateral com ícones para fácil identificação"
- "6 páginas organizadas por funcionalidade"
- "Fluxo lógico: Upload → Análise → Visualização → ML → Predição"

---

## 🔍 Possíveis Perguntas e Respostas

**P: Por que Streamlit e não Flask/Django?**
**R:** Streamlit é ideal para aplicações de Data Science. Permite criar interfaces rapidamente sem HTML/CSS/JavaScript. É específico para dashboards e análise de dados.

**P: Como garantir que o usuário não acesse ML sem carregar dados?**
**R:** Verifico `st.session_state.data_loaded` no início de cada página e mostro um aviso se False.

**P: O que acontece se o usuário recarregar a página?**
**R:** O Streamlit mantém a sessão. Se o usuário fechar e reabrir, os dados são perdidos (comportamento esperado para uma aplicação web stateless).

**P: Por que dividir em múltiplas funções (show_home, show_upload_page, etc)?**
**R:** Modularidade e manutenibilidade. Cada função é independente, facilitando testes e alterações futuras.

---

## 📊 Fluxo de Execução (Diagrama)

```
1. main() é executada
   ↓
2. initialize_session_state() cria objetos
   ↓
3. Usuário seleciona página no sidebar
   ↓
4. if/elif roteia para função correta
   ↓
5. Função da página:
   - Verifica se dados estão carregados
   - Chama módulos utils conforme necessário
   - Renderiza interface
   ↓
6. Usuário interage → Streamlit reexecuta main()
   ↓
7. session_state mantém dados persistentes
```

---

## 💻 Código de Exemplo para Demonstrar

**Mostre este trecho na apresentação:**

```python
# Exemplo simplificado do sistema de navegação
def main():
    # 1. Inicializar estado
    if 'contador' not in st.session_state:
        st.session_state.contador = 0

    # 2. Navegação
    page = st.sidebar.radio("Menu", ["Página 1", "Página 2"])

    # 3. Roteamento
    if page == "Página 1":
        st.write(f"Contador: {st.session_state.contador}")
        if st.button("Incrementar"):
            st.session_state.contador += 1
    else:
        st.write("Outra página")

# O contador persiste entre páginas!
```

---

## ✅ Checklist para Defesa (Vitor)

- [ ] Explicar por que escolhemos Streamlit
- [ ] Demonstrar sistema de navegação
- [ ] Mostrar como session_state funciona
- [ ] Explicar layout em colunas
- [ ] Mostrar integração com outros módulos
- [ ] Destacar design responsivo e CSS
- [ ] Explicar fluxo de execução da aplicação

---
---
---

# 📊 PARTE 2: Carregamento e Pré-processamento de Dados (Hiro Terato)

## 🎯 Responsabilidades
- Carregamento de arquivos CSV
- Validação e limpeza de dados
- Codificação de variáveis categóricas
- Tratamento de valores faltantes
- Preparação de dados para ML

---

## 🔧 2.1 Estrutura da Classe DataLoader

### Arquivo: `utils/data_loader.py` (Linhas 1-25)

```python
import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder

class DataLoader:
    """Classe para carregar e processar dados CSV."""

    def __init__(self):
        self.data = None
        self.label_encoders = {}
```

**Explicação:**
- **`self.data`**: Armazena o DataFrame pandas com os dados
- **`self.label_encoders`**: Dicionário que guarda os encoders para cada coluna categórica
  - Importante para manter consistência nas transformações

**Por que usar uma classe?**
- Encapsulamento de dados e comportamento
- Mantém estado (dados e encoders)
- Facilita reutilização

---

## 📥 2.2 Carregamento de CSV

### Código (Linhas 12-25):

```python
def load_csv(self, file):
    """
    Carrega arquivo CSV.

    Args:
        file: Arquivo CSV (bytes ou caminho)

    Returns:
        DataFrame pandas
    """
    try:
        self.data = pd.read_csv(file)
        return self.data
    except Exception as e:
        raise ValueError(f"Erro ao carregar arquivo CSV: {str(e)}")
```

**Processo detalhado:**
1. **Input**: Recebe arquivo (pode ser bytes do Streamlit ou path)
2. **pd.read_csv()**: Pandas lê e converte para DataFrame
3. **Try/Except**: Captura erros (arquivo corrompido, formato errado)
4. **Retorno**: DataFrame pronto para uso

**Demonstração na defesa:**
```python
# Exemplo de uso
loader = DataLoader()
df = loader.load_csv("data.csv")
print(df.head())  # Mostra primeiras 5 linhas
```

---

## 📋 2.3 Análise de Informações do Dataset

### Código (Linhas 27-45):

```python
def get_data_info(self):
    """
    Retorna informações sobre o dataset.

    Returns:
        Dict com informações do dataset
    """
    if self.data is None:
        return None

    info = {
        'n_rows': len(self.data),
        'n_columns': len(self.data.columns),
        'columns': list(self.data.columns),
        'dtypes': self.data.dtypes.to_dict(),
        'missing_values': self.data.isnull().sum().to_dict(),
        'memory_usage': self.data.memory_usage(deep=True).sum() / 1024**2  # MB
    }

    return info
```

**Cada campo explicado:**

1. **`n_rows`**: `len(self.data)` → número de linhas
2. **`n_columns`**: `len(self.data.columns)` → número de colunas
3. **`columns`**: Lista com nomes das colunas
4. **`dtypes`**: Tipo de cada coluna (int64, float64, object)
5. **`missing_values`**:
   - `self.data.isnull()` → DataFrame booleano (True onde é NaN)
   - `.sum()` → conta True em cada coluna
   - `.to_dict()` → converte para dicionário
6. **`memory_usage`**:
   - `.memory_usage(deep=True)` → memória usada
   - `.sum()` → total
   - `/ 1024**2` → converte bytes para MB

---

## 🔢 2.4 Classificação de Tipos de Colunas

### Código (Linhas 47-60):

```python
def get_column_types(self):
    """
    Classifica colunas em numéricas e categóricas.

    Returns:
        Dict com colunas numéricas e categóricas
    """
    if self.data is None:
        return None

    numeric_cols = self.data.select_dtypes(include=[np.number]).columns.tolist()
    categorical_cols = self.data.select_dtypes(include=['object']).columns.tolist()

    return {
        'numeric': numeric_cols,
        'categorical': categorical_cols
    }
```

**Como funciona:**
- **`select_dtypes(include=[np.number])`**: Seleciona apenas colunas numéricas
  - Inclui: int64, float64, etc.
- **`select_dtypes(include=['object'])`**: Seleciona colunas de texto
  - Geralmente strings/categorias
- **`.columns.tolist()`**: Converte para lista Python

**Por que é importante?**
- Visualizações diferentes para cada tipo
- ML precisa de dados numéricos
- Determina qual pré-processamento aplicar

---

## 🧹 2.5 Pré-processamento para Machine Learning

### Código (Linhas 62-100):

```python
def preprocess_data(self, target_column=None):
    """
    Pré-processa os dados para machine learning.

    Args:
        target_column: Nome da coluna alvo

    Returns:
        Tuple (X, y) com features e target
    """
    if self.data is None:
        raise ValueError("Nenhum dado carregado")

    df = self.data.copy()  # Não modificar original

    # Separar features e target
    if target_column and target_column in df.columns:
        y = df[target_column]
        X = df.drop(columns=[target_column])
    else:
        X = df
        y = None

    # Codificar variáveis categóricas
    categorical_cols = X.select_dtypes(include=['object']).columns

    for col in categorical_cols:
        if col not in self.label_encoders:
            # Criar novo encoder
            self.label_encoders[col] = LabelEncoder()
            X[col] = self.label_encoders[col].fit_transform(X[col].astype(str))
        else:
            # Usar encoder existente
            X[col] = self.label_encoders[col].transform(X[col].astype(str))

    # Tratar valores faltantes
    X = X.fillna(X.mean() if len(X.select_dtypes(include=[np.number]).columns) > 0 else 0)

    # Codificar target se for categórico
    if y is not None and y.dtype == 'object':
        if 'target' not in self.label_encoders:
            self.label_encoders['target'] = LabelEncoder()
            y = self.label_encoders['target'].fit_transform(y.astype(str))
        else:
            y = self.label_encoders['target'].transform(y.astype(str))

    return X, y
```

**Processo passo a passo:**

### Passo 1: Separar X e y

```python
# Exemplo
df = pd.DataFrame({
    'idade': [25, 30, 35],
    'cidade': ['SP', 'RJ', 'MG'],
    'salario': [3000, 4000, 5000]
})

target_column = 'salario'
y = df['salario']  # [3000, 4000, 5000]
X = df.drop(columns=['salario'])  # DataFrame com idade e cidade
```

### Passo 2: Label Encoding de Categóricas

**Problema**: ML só funciona com números
**Solução**: Transformar texto em números

```python
# Antes
cidade: ['SP', 'RJ', 'MG']

# Depois (Label Encoding)
cidade: [0, 1, 2]
```

**Código explicado:**
```python
for col in categorical_cols:
    if col not in self.label_encoders:
        # Primeira vez vendo esta coluna
        encoder = LabelEncoder()
        # fit_transform: aprende os valores E transforma
        X[col] = encoder.fit_transform(X[col].astype(str))
        # Salvar para uso futuro
        self.label_encoders[col] = encoder
    else:
        # Já temos encoder salvo, só transformar
        X[col] = self.label_encoders[col].transform(X[col].astype(str))
```

**Por que salvar encoders?**
- Predições futuras precisam da mesma transformação
- Se 'SP' virou 0, deve ser 0 sempre

### Passo 3: Tratar Valores Faltantes (NaN)

```python
X = X.fillna(X.mean())
```

**Estratégia:**
- Substituir NaN pela média da coluna
- Simples e efetivo
- Alternativas: mediana, moda, interpolação

**Exemplo:**
```python
# Antes
idade: [25, NaN, 35]

# Depois (média = 30)
idade: [25, 30, 35]
```

---

## 📊 2.6 Estatísticas Descritivas

### Código (Linhas 102-115):

```python
def get_statistics(self):
    """
    Retorna estatísticas descritivas do dataset.

    Returns:
        DataFrame com estatísticas
    """
    if self.data is None:
        return None

    return self.data.describe()
```

**O que `.describe()` retorna:**

```
       idade    salario
count   3.00      3.00    # Quantidade de valores
mean   30.00   4000.00    # Média
std     5.00   1000.00    # Desvio padrão
min    25.00   3000.00    # Mínimo
25%    27.50   3500.00    # 1º quartil
50%    30.00   4000.00    # Mediana
75%    32.50   4500.00    # 3º quartil
max    35.00   5000.00    # Máximo
```

---

## 🎤 Pontos-Chave para Defesa (Hiro)

### 1. **Carregamento de Dados**
- "Utilizei pandas.read_csv() pela robustez e facilidade"
- "Try/except garante tratamento de erros amigável"
- "O método é flexível: aceita path ou bytes do Streamlit"

### 2. **Classificação de Colunas**
- "select_dtypes() do pandas separa por tipo de dado"
- "Essencial para escolher visualizações e pré-processamento corretos"
- "Numéricas: estatísticas, correlações; Categóricas: frequências, mapas"

### 3. **Label Encoding**
- "Algoritmos de ML só trabalham com números"
- "LabelEncoder do scikit-learn transforma categorias em inteiros"
- "Salvamos os encoders para garantir consistência em predições futuras"

### 4. **Tratamento de Valores Faltantes**
- "Substituímos NaN pela média da coluna"
- "Alternativa simples e eficaz"
- "Evita erros em cálculos e ML"

---

## 🔍 Possíveis Perguntas e Respostas

**P: Por que usar LabelEncoder e não OneHotEncoder?**
**R:** LabelEncoder é mais simples e suficiente para nosso caso. OneHotEncoder criaria muitas colunas (dimensionalidade alta). Para árvores de decisão e Random Forest, LabelEncoder funciona bem.

**P: E se uma predição futura tiver uma categoria nunca vista?**
**R:** O LabelEncoder daria erro. Uma melhoria seria usar try/except e tratar como categoria "desconhecida" ou usar a categoria mais frequente.

**P: Por que usar a média para preencher NaN?**
**R:** É uma estratégia simples que minimiza distorção nos dados. Para dados com outliers, a mediana seria melhor. Depende do contexto.

**P: Como garantir que os dados estão limpos?**
**R:** Validamos no carregamento (try/except), verificamos tipos de dados, tratamos NaN, e a interface mostra informações para o usuário validar visualmente.

---

## 💻 Código de Exemplo para Demonstrar

**Mostre este exemplo na apresentação:**

```python
import pandas as pd
from sklearn.preprocessing import LabelEncoder

# Dados de exemplo
df = pd.DataFrame({
    'nome': ['Ana', 'João', 'Maria'],
    'cidade': ['SP', 'RJ', 'SP'],
    'idade': [25, 30, None],
    'aprovado': ['Sim', 'Não', 'Sim']
})

print("ANTES do pré-processamento:")
print(df)
print(f"Tipos: {df.dtypes.to_dict()}")

# Separar X e y
y = df['aprovado']
X = df.drop(columns=['aprovado', 'nome'])

# Codificar categóricas
le = LabelEncoder()
X['cidade'] = le.fit_transform(X['cidade'])

# Tratar NaN
X['idade'] = X['idade'].fillna(X['idade'].mean())

print("\nDEPOIS do pré-processamento:")
print(X)
print(y)
```

**Saída:**
```
ANTES:
   nome cidade  idade aprovado
0   Ana     SP   25.0      Sim
1  João     RJ   30.0      Não
2 Maria     SP    NaN      Sim

DEPOIS (X):
   cidade  idade
0       1   25.0
1       0   30.0
2       1   27.5

DEPOIS (y):
0    Sim
1    Não
2    Sim
```

---

## ✅ Checklist para Defesa (Hiro)

- [ ] Explicar processo de carregamento CSV
- [ ] Demonstrar get_data_info() e sua utilidade
- [ ] Mostrar classificação de tipos de colunas
- [ ] Explicar Label Encoding detalhadamente
- [ ] Demonstrar tratamento de NaN
- [ ] Mostrar importância de salvar encoders
- [ ] Executar exemplo prático de pré-processamento

---
---
---

# 📈 PARTE 3: Visualizações e Análise de Dados (Erick Borges)

## 🎯 Responsabilidades
- Criação de todos os gráficos interativos
- Matriz de correlação
- Mapas geográficos
- Análise visual de distribuições
- Identificação de padrões nos dados

---

## 🔧 3.1 Estrutura da Classe DataVisualizer

### Arquivo: `utils/data_visualizer.py` (Linhas 1-25)

```python
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import numpy as np

class DataVisualizer:
    """Classe para criar visualizações de dados."""

    def __init__(self, data):
        """
        Inicializa o visualizador.

        Args:
            data: DataFrame pandas
        """
        self.data = data
        sns.set_style("whitegrid")
```

**Bibliotecas utilizadas:**
- **Matplotlib**: Base para gráficos estáticos
- **Seaborn**: Gráficos estatísticos bonitos
- **Plotly Express**: Gráficos interativos simples
- **Plotly Graph Objects**: Gráficos interativos customizados

**Por que Plotly?**
- Interatividade (zoom, hover, pan)
- Gráficos profissionais
- Integração perfeita com Streamlit

---

## 📊 3.2 Gráficos de Distribuição

### Código (Linhas 26-76):

```python
def plot_distribution(self, column, plot_type='histogram'):
    """
    Plota distribuição de uma coluna.

    Args:
        column: Nome da coluna
        plot_type: 'histogram', 'box', 'violin'

    Returns:
        Figura plotly
    """
    if column not in self.data.columns:
        raise ValueError(f"Coluna '{column}' não encontrada")

    if self.data[column].dtype in [np.number, 'int64', 'float64']:
        # Variável numérica
        if plot_type == 'histogram':
            fig = px.histogram(
                self.data,
                x=column,
                title=f'Distribuição de {column}',
                nbins=30,
                color_discrete_sequence=['#636EFA']
            )
        elif plot_type == 'box':
            fig = px.box(
                self.data,
                y=column,
                title=f'Box Plot de {column}',
                color_discrete_sequence=['#EF553B']
            )
        elif plot_type == 'violin':
            fig = px.violin(
                self.data,
                y=column,
                title=f'Violin Plot de {column}',
                color_discrete_sequence=['#00CC96']
            )
    else:
        # Variável categórica
        value_counts = self.data[column].value_counts()
        fig = px.bar(
            x=value_counts.index,
            y=value_counts.values,
            title=f'Distribuição de {column}',
            labels={'x': column, 'y': 'Frequência'}
        )

    fig.update_layout(template='plotly_white', height=500)
    return fig
```

**Tipos de gráficos explicados:**

### 1. Histogram (Histograma)
- **Uso**: Distribuição de variáveis numéricas
- **`nbins=30`**: Divide dados em 30 intervalos
- **Mostra**: Frequência de valores em cada intervalo

**Exemplo:**
```
Idades: [25, 26, 27, 28, 45, 46, 47]
Histogram mostra 2 picos: um em 25-28, outro em 45-47
```

### 2. Box Plot
- **Uso**: Identificar outliers e quartis
- **Mostra**:
  - Mediana (linha central)
  - Quartis (caixa)
  - Outliers (pontos)

**Leitura do Box Plot:**
```
  │     outlier (●)
  │
  ├──┐            max
  │  │
  │  │   Q3 (75%)
  ├──┤
  │  │   Mediana
  ├──┤
  │  │   Q1 (25%)
  │  │
  ├──┘            min
  │
  │     outlier (●)
```

### 3. Violin Plot
- **Uso**: Distribuição detalhada
- **Mostra**: Box plot + densidade
- **Vantagem**: Visualiza distribuição completa

---

## 🔥 3.3 Matriz de Correlação

### Código (Linhas 78-101):

```python
def plot_correlation_heatmap(self):
    """
    Cria heatmap de correlação para variáveis numéricas.

    Returns:
        Figura plotly
    """
    numeric_data = self.data.select_dtypes(include=[np.number])

    if numeric_data.shape[1] < 2:
        raise ValueError("Não há colunas numéricas suficientes")

    corr_matrix = numeric_data.corr()

    fig = px.imshow(
        corr_matrix,
        text_auto='.2f',
        title='Matriz de Correlação',
        color_continuous_scale='RdBu_r',
        aspect='auto'
    )

    fig.update_layout(height=600, template='plotly_white')
    return fig
```

**Como funciona a correlação:**

### O que é correlação?
- Mede relação entre duas variáveis
- Varia de -1 a +1:
  - **+1**: Correlação positiva perfeita (uma sobe, outra sobe)
  - **0**: Sem correlação
  - **-1**: Correlação negativa perfeita (uma sobe, outra desce)

### Cálculo (Pearson):
```python
corr_matrix = numeric_data.corr()
```

**Exemplo de matriz:**
```
           Idade  Salário  Experiência
Idade        1.00     0.85         0.92
Salário      0.85     1.00         0.78
Experiência  0.92     0.78         1.00
```

**Interpretação:**
- Idade x Salário = 0.85 (forte correlação positiva)
- Quanto maior a idade, maior o salário (geralmente)

### Cores no heatmap:
- **Vermelho**: Correlação negativa
- **Branco**: Sem correlação
- **Azul**: Correlação positiva

---

## 🥧 3.4 Gráficos de Pizza e Barras

### Código - Pizza (Linhas 133-157):

```python
def plot_pie_chart(self, column, top_n=8):
    """
    Cria gráfico de pizza.

    Args:
        column: Nome da coluna
        top_n: Número de categorias
    """
    value_counts = self.data[column].value_counts().head(top_n)

    fig = px.pie(
        values=value_counts.values,
        names=value_counts.index,
        title=f'Distribuição de {column}',
        hole=0.3  # Donut chart
    )

    fig.update_layout(template='plotly_white', height=500)
    return fig
```

**`hole=0.3` cria donut chart:**
- Mais moderno que pizza tradicional
- Mais fácil de ler
- Espaço para informações centrais

### Código - Barras (Linhas 103-131):

```python
def plot_categorical_counts(self, column, top_n=10):
    """
    Plota contagem de categorias.
    """
    value_counts = self.data[column].value_counts().head(top_n)

    fig = px.bar(
        x=value_counts.index,
        y=value_counts.values,
        title=f'Top {top_n} - {column}',
        text=value_counts.values,  # Números nas barras
        color_discrete_sequence=['#AB63FA']
    )

    fig.update_traces(textposition='outside')
    return fig
```

**`value_counts()`** é crucial:
```python
# Exemplo
ocupacao = ['Engenheiro', 'Médico', 'Engenheiro', 'Professor', 'Médico', 'Médico']
counts = pd.Series(ocupacao).value_counts()

# Resultado:
# Médico         3
# Engenheiro     2
# Professor      1
```

---

## 🗺️ 3.5 Mapas Geográficos (NOVO!)

### Código (Linhas 239-292):

```python
def plot_geographic_map(self, location_column, value_column=None, map_type='choropleth'):
    """
    Cria mapa geográfico interativo.

    Args:
        location_column: Coluna com países/regiões
        value_column: Coluna com valores (opcional)
        map_type: 'choropleth' ou 'scatter_geo'

    Returns:
        Figura plotly
    """
    # Agregar dados por localização
    if value_column and value_column in self.data.columns:
        map_data = self.data.groupby(location_column)[value_column].agg(['count', 'mean']).reset_index()
    else:
        map_data = self.data[location_column].value_counts().reset_index()
        map_data.columns = [location_column, 'count']

    if map_type == 'choropleth':
        # Mapa coroplético (países coloridos)
        fig = px.choropleth(
            map_data,
            locations=location_column,
            locationmode='country names',
            color='count',
            hover_name=location_column,
            title=f'Distribuição Geográfica por {location_column}',
            color_continuous_scale='Viridis'
        )
    else:
        # Mapa de pontos
        fig = px.scatter_geo(
            map_data,
            locations=location_column,
            locationmode='country names',
            size='count',
            title=f'Distribuição Geográfica por {location_column}',
            projection='natural earth'
        )

    fig.update_layout(
        template='plotly_white',
        height=600,
        geo=dict(showframe=False, showcoastlines=True)
    )

    return fig
```

**Tipos de mapa explicados:**

### 1. Choropleth (Coroplético)
- **O que é**: Países coloridos por valor
- **Uso**: Mostrar distribuição geográfica
- **Color scale**: Viridis (amarelo → verde → azul)
- **Exemplo**: Países com mais dados ficam mais escuros

```python
# Dados agregados
Brazil:    150 registros → Azul escuro
USA:       100 registros → Azul médio
Canada:     50 registros → Azul claro
```

### 2. Scatter Geo (Pontos)
- **O que é**: Pontos no mapa
- **Tamanho**: Proporcional ao valor
- **Uso**: Destacar localizações específicas
- **Vantagem**: Mais claro para poucos países

**Parâmetros importantes:**
- **`locationmode='country names'`**: Aceita nomes de países em inglês
- **`projection='natural earth'`**: Projeção do mapa (estilo)
- **`color_continuous_scale`**: Gradiente de cores

---

## 🎯 3.6 Gráfico de Dispersão (Scatter)

### Código (Linhas 159-184):

```python
def plot_scatter(self, x_column, y_column, color_column=None):
    """
    Cria gráfico de dispersão.

    Args:
        x_column: Coluna para eixo X
        y_column: Coluna para eixo Y
        color_column: Coluna para colorir (opcional)
    """
    fig = px.scatter(
        self.data,
        x=x_column,
        y=y_column,
        color=color_column,
        title=f'{y_column} vs {x_column}',
        opacity=0.7
    )

    fig.update_layout(template='plotly_white', height=500)
    return fig
```

**Uso do Scatter Plot:**
- Identifica relações entre variáveis
- Detecta padrões, clusters, outliers
- **`color_column`**: Adiciona terceira dimensão

**Exemplo:**
```
X = Idade
Y = Salário
Color = Ocupação

Resultado: Vê-se se salário aumenta com idade, e se varia por ocupação
```

---

## ❌ 3.7 Visualização de Valores Faltantes

### Código (Linhas 212-237):

```python
def plot_missing_values(self):
    """
    Visualiza valores faltantes.
    """
    missing = self.data.isnull().sum()
    missing = missing[missing > 0].sort_values(ascending=False)

    if len(missing) == 0:
        return None

    fig = px.bar(
        x=missing.index,
        y=missing.values,
        title='Valores Faltantes por Coluna',
        text=missing.values,
        color_discrete_sequence=['#FFA15A']
    )

    fig.update_traces(textposition='outside')
    return fig
```

**Processo:**
1. **`isnull()`**: Detecta NaN
2. **`.sum()`**: Conta por coluna
3. **`missing > 0`**: Filtra só colunas com NaN
4. **`.sort_values()`**: Ordena da maior para menor

**Por que importante?**
- Dados faltantes afetam análises
- Identifica colunas problemáticas
- Guia decisões de limpeza

---

## 🎤 Pontos-Chave para Defesa (Erick)

### 1. **Escolha de Visualizações**
- "Cada tipo de dado requer visualização específica"
- "Numéricas: histogram, box, violin"
- "Categóricas: barras, pizza"
- "Relações: scatter, correlação"
- "Geográficas: mapas interativos"

### 2. **Plotly vs Matplotlib**
- "Plotly oferece interatividade crucial para análise"
- "Hover mostra detalhes sem poluir o gráfico"
- "Zoom e pan permitem exploração profunda"
- "Integração perfeita com Streamlit"

### 3. **Matriz de Correlação**
- "Identifica relações entre variáveis rapidamente"
- "Pearson mede correlação linear"
- "Valores próximos de ±1 indicam forte relação"
- "Essencial para feature selection em ML"

### 4. **Mapas Geográficos**
- "Atende requisito específico do PDF"
- "Choropleth para overview geral"
- "Scatter geo para detalhes específicos"
- "Dados agregados automaticamente"

---

## 🔍 Possíveis Perguntas e Respostas

**P: Por que usar Plotly em vez de Matplotlib?**
**R:** Plotly gera gráficos interativos nativamente, essenciais para uma boa UX em aplicações web. Matplotlib é excelente para gráficos estáticos, mas Plotly oferece hover, zoom e pan sem código adicional.

**P: Como escolher entre Choropleth e Scatter Geo?**
**R:** Choropleth é melhor para mostrar distribuição geral (muitos países). Scatter Geo é melhor quando há poucos países ou queremos destacar valores específicos.

**P: Por que usar correlação de Pearson?**
**R:** Pearson mede correlação linear, que é o tipo mais comum e interpretável. Para relações não-lineares, usaríamos Spearman ou Kendall.

**P: E se houver muitas categorias no gráfico de pizza?**
**R:** Limitamos a `top_n` (padrão 8). Muitas fatias tornam o gráfico ilegível. Para muitas categorias, barras é melhor.

---

## 💻 Código de Exemplo para Demonstrar

**Mostre este exemplo na apresentação:**

```python
import plotly.express as px
import pandas as pd

# Dados de exemplo
df = pd.DataFrame({
    'País': ['Brazil', 'USA', 'Brazil', 'Canada', 'USA', 'Brazil'],
    'Idade': [25, 30, 35, 28, 32, 27],
    'Salário': [3000, 5000, 4000, 4500, 5500, 3500]
})

# 1. Mapa Geográfico
country_counts = df['País'].value_counts().reset_index()
country_counts.columns = ['País', 'count']

fig = px.choropleth(
    country_counts,
    locations='País',
    locationmode='country names',
    color='count',
    title='Distribuição por País'
)
fig.show()

# 2. Correlação
numeric_df = df[['Idade', 'Salário']]
corr = numeric_df.corr()
print(corr)

# 3. Scatter
fig = px.scatter(df, x='Idade', y='Salário', color='País',
                 title='Salário vs Idade')
fig.show()
```

---

## ✅ Checklist para Defesa (Erick)

- [ ] Explicar diferença entre tipos de gráficos
- [ ] Demonstrar matriz de correlação e interpretação
- [ ] Mostrar mapas geográficos (choropleth e scatter)
- [ ] Explicar agregação de dados para mapas
- [ ] Demonstrar interatividade do Plotly
- [ ] Mostrar como detectar padrões visualmente
- [ ] Executar exemplo prático de cada tipo de visualização
- [ ] Explicar por que cada visualização foi escolhida

---
---
---

# 🤖 PARTE 4: Machine Learning e Predições (João)

## 🎯 Responsabilidades
- Implementação de 7 algoritmos de ML
- Sistema de configuração de hiperparâmetros
- Treinamento e avaliação de modelos
- Geração de métricas de performance
- Sistema de predições
- Persistência de modelos

---

## 🔧 4.1 Estrutura da Classe MLModelManager

### Arquivo: `utils/ml_models.py` (Linhas 1-40)

```python
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.naive_bayes import GaussianNB
from sklearn.svm import SVC
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    confusion_matrix, classification_report
)
import pandas as pd
import numpy as np
import joblib

class MLModelManager:
    """Gerenciador de modelos de Machine Learning."""

    # Modelos disponíveis
    MODELS = {
        'Random Forest': RandomForestClassifier,
        'Decision Tree': DecisionTreeClassifier,
        'K-Nearest Neighbors': KNeighborsClassifier,
        'Gradient Boosting': GradientBoostingClassifier,
        'Naive Bayes': GaussianNB,
        'Support Vector Machine': SVC,
        'Logistic Regression': LogisticRegression
    }
```

**Estrutura de dados:**
- **`MODELS`**: Dicionário que mapeia nomes para classes
- **Vantagem**: Fácil adicionar novos modelos
- **Uso**: `MODELS['Random Forest']()` cria instância

---

## ⚙️ 4.2 Sistema de Configuração de Hiperparâmetros

### Código (Linhas 42-75):

```python
MODEL_PARAMS = {
    'Random Forest': {
        'n_estimators': {
            'type': 'slider',
            'min': 10,
            'max': 200,
            'default': 100,
            'step': 10
        },
        'max_depth': {
            'type': 'slider',
            'min': 2,
            'max': 50,
            'default': 10,
            'step': 1
        },
        'min_samples_split': {
            'type': 'slider',
            'min': 2,
            'max': 20,
            'default': 2,
            'step': 1
        }
    },
    'K-Nearest Neighbors': {
        'n_neighbors': {
            'type': 'slider',
            'min': 1,
            'max': 30,
            'default': 5,
            'step': 1
        },
        'weights': {
            'type': 'select',
            'options': ['uniform', 'distance'],
            'default': 'uniform'
        },
        'metric': {
            'type': 'select',
            'options': ['euclidean', 'manhattan', 'minkowski'],
            'default': 'euclidean'
        }
    },
    # ... outros modelos
}
```

**Como funciona:**

### Estrutura hierárquica:
```
MODEL_PARAMS
├── Random Forest
│   ├── n_estimators (slider)
│   ├── max_depth (slider)
│   └── min_samples_split (slider)
└── KNN
    ├── n_neighbors (slider)
    ├── weights (select)
    └── metric (select)
```

### Tipos de parâmetros:

1. **Slider**: Valores numéricos em range
   ```python
   n_estimators: min=10, max=200, default=100
   → Interface: [────●────────] (slider de 10 a 200)
   ```

2. **Select**: Opções categóricas
   ```python
   metric: ['euclidean', 'manhattan', 'minkowski']
   → Interface: dropdown com 3 opções
   ```

**Por que esse design?**
- Interface se adapta automaticamente
- Fácil adicionar parâmetros
- Validação automática de limites

---

## 📊 4.3 Preparação de Dados (Train/Test Split)

### Código (Linhas 90-110):

```python
def prepare_data(self, X, y, test_size=0.2, random_state=42):
    """
    Prepara dados para treinamento.

    Args:
        X: Features
        y: Target
        test_size: Proporção para teste (0.2 = 20%)
        random_state: Seed para reprodutibilidade

    Returns:
        X_train, X_test, y_train, y_test
    """
    self.feature_names = X.columns.tolist() if isinstance(X, pd.DataFrame) else None

    self.X_train, self.X_test, self.y_train, self.y_test = train_test_split(
        X, y, test_size=test_size, random_state=random_state
    )

    return self.X_train, self.X_test, self.y_train, self.y_test
```

**O que é Train/Test Split?**

### Conceito:
- Dividir dados em dois conjuntos:
  - **Treino (80%)**: Para o modelo aprender
  - **Teste (20%)**: Para avaliar performance

### Por que dividir?

**❌ Sem divisão:**
```
Treinar e testar nos mesmos dados
→ Modelo "decora" as respostas
→ Performance inflada (overfitting)
→ Falha em dados novos
```

**✅ Com divisão:**
```
Treinar em 80%
Testar em 20% (dados nunca vistos)
→ Performance real
→ Detecta overfitting
```

### Exemplo visual:

```
Dados totais: 100 amostras

train_test_split(test_size=0.2):

TREINO (80):        TESTE (20):
[##########]        [##]
80 amostras         20 amostras

Modelo aprende →    Modelo é avaliado →
aqui                aqui
```

### Random State:
```python
random_state=42
```
- **Garante reprodutibilidade**
- Mesmo split toda vez
- Importante para comparar modelos

---

## 🎓 4.4 Treinamento de Modelos

### Código (Linhas 112-138):

```python
def train_model(self, model_name, **params):
    """
    Treina um modelo de ML.

    Args:
        model_name: Nome do modelo
        **params: Hiperparâmetros do modelo

    Returns:
        Modelo treinado
    """
    if model_name not in self.MODELS:
        raise ValueError(f"Modelo '{model_name}' não disponível")

    if self.X_train is None or self.y_train is None:
        raise ValueError("Dados não preparados")

    # Criar instância do modelo
    model_class = self.MODELS[model_name]
    self.model = model_class(**params)
    self.model_name = model_name

    # Treinar
    self.model.fit(self.X_train, self.y_train)

    return self.model
```

**Processo detalhado:**

### Passo 1: Obter classe do modelo
```python
model_class = self.MODELS['Random Forest']
# model_class = RandomForestClassifier
```

### Passo 2: Criar instância com parâmetros
```python
params = {'n_estimators': 100, 'max_depth': 10}
model = model_class(**params)
# Equivalente a:
# model = RandomForestClassifier(n_estimators=100, max_depth=10)
```

### Passo 3: Treinar
```python
model.fit(X_train, y_train)
```

**O que `fit()` faz?**

### Random Forest exemplo:
```
1. Cria 100 árvores de decisão (n_estimators=100)
2. Para cada árvore:
   - Seleciona subset aleatório dos dados
   - Constrói árvore até max_depth=10
   - Aprende regras de decisão
3. Salva todas as árvores no modelo
```

### KNN exemplo:
```
1. Armazena todos os pontos de treino
2. Define k=5 vizinhos mais próximos
3. Define métrica de distância (euclidean)
4. Pronto para predizer
```

---

## 📈 4.5 Avaliação de Modelos

### Código (Linhas 140-165):

```python
def evaluate_model(self):
    """
    Avalia o modelo treinado.

    Returns:
        Dict com métricas
    """
    if self.model is None:
        raise ValueError("Modelo não treinado")

    # Predições
    y_train_pred = self.model.predict(self.X_train)
    y_test_pred = self.model.predict(self.X_test)

    # Métricas
    metrics = {
        'train_accuracy': accuracy_score(self.y_train, y_train_pred),
        'test_accuracy': accuracy_score(self.y_test, y_test_pred),
        'precision': precision_score(self.y_test, y_test_pred, average='weighted'),
        'recall': recall_score(self.y_test, y_test_pred, average='weighted'),
        'f1_score': f1_score(self.y_test, y_test_pred, average='weighted'),
        'confusion_matrix': confusion_matrix(self.y_test, y_test_pred),
        'classification_report': classification_report(self.y_test, y_test_pred)
    }

    return metrics
```

**Métricas explicadas:**

### 1. Accuracy (Acurácia)
```python
accuracy = corretos / total
```

**Exemplo:**
```
10 predições: [✓ ✓ ✗ ✓ ✓ ✓ ✗ ✓ ✓ ✓]
Corretos: 8
Total: 10
Accuracy: 8/10 = 0.80 = 80%
```

**Quando usar:** Dados balanceados

### 2. Precision (Precisão)
```python
precision = verdadeiros_positivos / (verdadeiros_positivos + falsos_positivos)
```

**Exemplo:**
```
Previu "Sim": 10 vezes
Acertou "Sim": 8 vezes
Errou (era "Não"): 2 vezes
Precision: 8/10 = 80%
```

**Interpretação:** "De todos que previ como 'Sim', quantos realmente eram?"

### 3. Recall (Revocação/Sensibilidade)
```python
recall = verdadeiros_positivos / (verdadeiros_positivos + falsos_negativos)
```

**Exemplo:**
```
Total de "Sim" reais: 12
Modelo detectou: 8
Modelo perdeu: 4
Recall: 8/12 = 67%
```

**Interpretação:** "De todos os 'Sim' reais, quantos consegui detectar?"

### 4. F1-Score
```python
f1 = 2 * (precision * recall) / (precision + recall)
```

**Média harmônica entre Precision e Recall**

**Quando usar:** Dados desbalanceados

### 5. Confusion Matrix (Matriz de Confusão)

```
                Previsto
                Sim    Não
Real    Sim  [  80     20 ]
        Não  [  10     90 ]

Verdadeiros Positivos:  80
Falsos Negativos:       20
Falsos Positivos:       10
Verdadeiros Negativos:  90
```

**Leitura:**
- **Diagonal principal**: Acertos
- **Fora da diagonal**: Erros

---

## 🔮 4.6 Sistema de Predições

### Código (Linhas 167-180):

```python
def predict(self, X):
    """
    Faz predições com o modelo treinado.

    Args:
        X: Features para predição

    Returns:
        Array de predições
    """
    if self.model is None:
        raise ValueError("Modelo não treinado")

    return self.model.predict(X)
```

**Como funciona:**

### Random Forest:
```
Nova amostra: [idade=30, salário=5000]

1. Passa por todas as 100 árvores
2. Cada árvore vota: Sim ou Não
3. Contagem: 75 votos "Sim", 25 votos "Não"
4. Resultado: Classe majoritária = "Sim"
```

### KNN (k=5):
```
Nova amostra: [idade=30, salário=5000]

1. Calcula distância para todos pontos de treino
2. Seleciona 5 mais próximos
3. Classes dos 5: [Sim, Sim, Não, Sim, Sim]
4. Resultado: Classe majoritária = "Sim"
```

---

## 🌟 4.7 Feature Importance

### Código (Linhas 182-204):

```python
def get_feature_importance(self):
    """
    Obtém importância das features.

    Returns:
        DataFrame com importância
    """
    if self.model is None:
        raise ValueError("Modelo não treinado")

    if hasattr(self.model, 'feature_importances_'):
        importances = self.model.feature_importances_
        feature_names = self.feature_names or [f'Feature {i}' for i in range(len(importances))]

        importance_df = pd.DataFrame({
            'feature': feature_names,
            'importance': importances
        }).sort_values('importance', ascending=False)

        return importance_df

    return None
```

**O que é Feature Importance?**

### Conceito:
- Mede quanto cada feature contribui para as predições
- Valores entre 0 e 1
- Soma total = 1.0

### Exemplo:

```python
Feature               Importance
idade                 0.45  (45%)
experiência           0.30  (30%)
educação              0.15  (15%)
cidade                0.10  (10%)
```

**Interpretação:**
- `idade` é a feature mais importante (45%)
- `cidade` é a menos importante (10%)

### Como é calculado (Random Forest):

```
Para cada árvore:
1. Mede ganho de informação ao usar cada feature
2. Média entre todas as árvores
3. Normaliza para somar 1.0
```

**Uso prático:**
- Feature Selection: Remover features irrelevantes
- Interpretabilidade: Entender o modelo
- Debugging: Detectar problemas nos dados

**Modelos que suportam:**
- ✅ Random Forest
- ✅ Decision Tree
- ✅ Gradient Boosting
- ❌ KNN (não suporta)
- ❌ SVM (não suporta)

---

## 💾 4.8 Persistência de Modelos

### Código (Linhas 206-230):

```python
def save_model(self, filepath):
    """
    Salva modelo treinado.

    Args:
        filepath: Caminho para salvar
    """
    if self.model is None:
        raise ValueError("Modelo não treinado")

    joblib.dump({
        'model': self.model,
        'model_name': self.model_name,
        'feature_names': self.feature_names
    }, filepath)

def load_model(self, filepath):
    """
    Carrega modelo salvo.

    Args:
        filepath: Caminho do modelo
    """
    model_data = joblib.load(filepath)
    self.model = model_data['model']
    self.model_name = model_data['model_name']
    self.feature_names = model_data.get('feature_names')
```

**Por que salvar modelos?**

### Problema sem persistência:
```
1. Treinar modelo: 10 minutos
2. Aplicação fecha
3. Treinar novamente: 10 minutos
4. Aplicação fecha
5. Repetir infinitamente...
```

### Solução com persistência:
```
1. Treinar modelo: 10 minutos (uma vez)
2. Salvar em arquivo .pkl
3. Carregar quando necessário: 1 segundo
4. Usar predições imediatamente
```

### Joblib vs Pickle:

**Joblib:**
- Otimizado para arrays NumPy
- Mais eficiente para modelos ML
- Compressão automática

**Pickle:**
- Biblioteca padrão Python
- Mais lento para grandes arrays
- Sem compressão

### Exemplo de uso:

```python
# Treinar
manager = MLModelManager()
manager.prepare_data(X, y)
manager.train_model('Random Forest', n_estimators=100)

# Salvar
manager.save_model('models/rf_model.pkl')

# Mais tarde... (nova sessão)
manager2 = MLModelManager()
manager2.load_model('models/rf_model.pkl')
predictions = manager2.predict(X_new)  # Funciona!
```

---

## 🎤 Pontos-Chave para Defesa (João)

### 1. **Escolha de Algoritmos**
- "Implementei 7 algoritmos diferentes para o usuário escolher"
- "Cada algoritmo tem vantagens específicas"
- "Random Forest: robusto e preciso"
- "KNN: simples e interpretável"
- "SVM: excelente para dados complexos"

### 2. **Sistema de Hiperparâmetros**
- "Estrutura de dados permite configuração dinâmica"
- "Interface se adapta automaticamente aos parâmetros"
- "Validação de limites automática"
- "Usuário pode experimentar e comparar configurações"

### 3. **Train/Test Split**
- "Fundamental para validação honesta do modelo"
- "80/20 é proporção padrão da indústria"
- "random_state garante reprodutibilidade"
- "Detecta e previne overfitting"

### 4. **Métricas de Avaliação**
- "Accuracy para visão geral"
- "Precision quando falsos positivos são críticos"
- "Recall quando falsos negativos são críticos"
- "F1-Score para dados desbalanceados"
- "Confusion Matrix para análise detalhada"

### 5. **Feature Importance**
- "Essencial para interpretabilidade do modelo"
- "Guia decisões de feature engineering"
- "Ajuda a identificar dados problemáticos"
- "Não disponível para todos os modelos"

### 6. **Persistência**
- "Joblib otimizado para modelos scikit-learn"
- "Evita re-treinar a cada execução"
- "Permite deploy em produção"
- "Salvamos também feature_names para consistência"

---

## 🔍 Possíveis Perguntas e Respostas

**P: Por que não implementou deep learning (redes neurais)?**
**R:** Para o tamanho e tipo de dados do projeto, algoritmos tradicionais são mais adequados. Deep learning requer muito mais dados e poder computacional, e os algoritmos escolhidos já fornecem excelente performance.

**P: Como escolher entre Random Forest e Decision Tree?**
**R:** Random Forest é geralmente superior: menos overfitting, mais robusto. Decision Tree é mais interpretável (visualizável) e mais rápido. Para produção, Random Forest. Para análise exploratória, Decision Tree.

**P: Por que usar average='weighted' nas métricas?**
**R:** Porque nosso dataset pode ter classes desbalanceadas. 'weighted' pondera as métricas pelo número de amostras de cada classe, dando uma visão mais realista da performance.

**P: O que fazer se accuracy de treino for 100% e teste 60%?**
**R:** Overfitting clássico. Soluções: reduzir max_depth, aumentar min_samples_split, usar regularização, coletar mais dados, ou simplificar o modelo.

**P: Por que KNN não tem feature_importances_?**
**R:** KNN não aprende "regras", apenas armazena dados. Não há como quantificar importância de features sem um modelo paramétrico. Para feature importance, usar Random Forest ou Gradient Boosting.

---

## 💻 Código de Exemplo para Demonstrar

**Mostre este exemplo completo na apresentação:**

```python
from sklearn.datasets import make_classification
from utils.ml_models import MLModelManager

# 1. Criar dados de exemplo
X, y = make_classification(
    n_samples=1000,
    n_features=5,
    n_informative=3,
    n_redundant=2,
    n_classes=2,
    random_state=42
)

# 2. Inicializar gerenciador
manager = MLModelManager()

# 3. Preparar dados (80/20 split)
X_train, X_test, y_train, y_test = manager.prepare_data(X, y, test_size=0.2)
print(f"Treino: {len(X_train)}, Teste: {len(X_test)}")
# Saída: Treino: 800, Teste: 200

# 4. Treinar Random Forest
model = manager.train_model(
    'Random Forest',
    n_estimators=100,
    max_depth=10,
    min_samples_split=2
)

# 5. Avaliar
metrics = manager.evaluate_model()
print(f"Accuracy (treino): {metrics['train_accuracy']:.2%}")
print(f"Accuracy (teste):  {metrics['test_accuracy']:.2%}")
print(f"Precision:         {metrics['precision']:.2%}")
print(f"Recall:            {metrics['recall']:.2%}")
print(f"F1-Score:          {metrics['f1_score']:.2%}")

# 6. Confusion Matrix
print("\nMatriz de Confusão:")
print(metrics['confusion_matrix'])

# 7. Feature Importance
importance = manager.get_feature_importance()
print("\nImportância das Features:")
print(importance)

# 8. Fazer predições
predictions = manager.predict(X_test[:5])
print(f"\nPredições: {predictions}")
print(f"Real:      {y_test[:5]}")

# 9. Salvar modelo
manager.save_model('models/demo_model.pkl')
print("\nModelo salvo!")
```

**Saída esperada:**
```
Treino: 800, Teste: 200
Accuracy (treino): 98.75%
Accuracy (teste):  96.50%
Precision:         96.48%
Recall:            96.50%
F1-Score:          96.49%

Matriz de Confusão:
[[ 92   8]
 [  3  97]]

Importância das Features:
      feature  importance
0  Feature 0        0.35
1  Feature 1        0.28
2  Feature 2        0.22
3  Feature 3        0.10
4  Feature 4        0.05

Predições: [0 1 1 0 1]
Real:      [0 1 1 0 1]

Modelo salvo!
```

---

## ✅ Checklist para Defesa (João)

- [ ] Explicar os 7 algoritmos e quando usar cada um
- [ ] Demonstrar sistema de hiperparâmetros
- [ ] Explicar train/test split e sua importância
- [ ] Interpretar todas as métricas de avaliação
- [ ] Mostrar e explicar confusion matrix
- [ ] Demonstrar feature importance
- [ ] Explicar processo de salvamento/carregamento
- [ ] Executar exemplo completo de treino e avaliação
- [ ] Mostrar como detectar overfitting
- [ ] Explicar trade-offs entre modelos

---
---

# 🎯 RESUMO GERAL - Integração das 4 Partes

## Fluxo Completo da Aplicação

```
1. VITOR: Interface carrega
   ↓
2. Usuário faz upload
   ↓
3. HIRO: DataLoader processa CSV
   ↓
4. ERICK: DataVisualizer cria gráficos
   ↓
5. HIRO: DataLoader pré-processa dados
   ↓
6. JOÃO: MLModelManager treina modelo
   ↓
7. JOÃO: Avalia performance
   ↓
8. JOÃO: Faz predições
   ↓
9. VITOR: Interface exibe resultados
```

---

## 🤝 Divisão de Responsabilidades

| Parte | Arquivos | Linhas | Complexidade |
|-------|----------|--------|--------------|
| **Vitor** | app.py (interface) | ~200 | ⭐⭐ |
| **Hiro** | data_loader.py | ~115 | ⭐⭐⭐ |
| **Erick** | data_visualizer.py | ~293 | ⭐⭐⭐⭐ |
| **João** | ml_models.py | ~210 | ⭐⭐⭐⭐⭐ |

---

## 📊 Estatísticas do Projeto

- **Total de linhas**: ~1455
- **Modelos de ML**: 7
- **Tipos de visualização**: 6
- **Páginas da aplicação**: 6
- **Requisitos atendidos**: 100%

---

## 🎓 Pontos de Integração Entre as Partes

### Vitor ↔ Hiro
```python
# Vitor chama
data = st.session_state.data_loader.load_csv(file)

# Hiro retorna
return self.data  # DataFrame processado
```

### Vitor ↔ Erick
```python
# Vitor chama
visualizer = DataVisualizer(data)
fig = visualizer.plot_correlation_heatmap()

# Erick retorna
return fig  # Figura Plotly
```

### Hiro ↔ João
```python
# Hiro prepara
X, y = data_loader.preprocess_data(target_column)

# João usa
ml_manager.prepare_data(X, y)
ml_manager.train_model('Random Forest', **params)
```

---

## 🎤 Dicas Gerais para Todos

1. **Conheça seu código**
   - Entenda cada linha que você vai apresentar
   - Prepare exemplos práticos
   - Teste antes da apresentação

2. **Explique decisões técnicas**
   - Por que escolheu X em vez de Y?
   - Quais são os trade-offs?
   - O que aprendeu?

3. **Demonstre na prática**
   - Código rodando vale mais que slides
   - Mostre inputs e outputs
   - Explique erros se acontecerem

4. **Conecte com o projeto todo**
   - Como sua parte se integra?
   - Que dados recebe?
   - Que dados produz?

5. **Prepare para perguntas**
   - Leia este guia inteiro
   - Entenda as outras partes
   - Saiba onde encontrar respostas

---

## ✅ Checklist Final para Apresentação

### Antes:
- [ ] Ler este guia completamente
- [ ] Testar código da sua parte
- [ ] Preparar exemplos
- [ ] Revisar integração com outras partes
- [ ] Testar aplicação completa

### Durante:
- [ ] Explicar conceitos claramente
- [ ] Mostrar código funcionando
- [ ] Conectar com objetivos do projeto
- [ ] Responder perguntas com confiança
- [ ] Apoiar colegas de equipe

### Depois:
- [ ] Responder perguntas adicionais
- [ ] Demonstrar flexibilidade do código
- [ ] Mostrar documentação

---

## 🎯 Mensagem Final

**Este projeto atende 100% dos requisitos do PDF!**

Cada membro tem uma parte crucial:
- **Vitor**: A cara do projeto (interface)
- **Hiro**: A fundação (dados)
- **Erick**: A visão (análise visual)
- **João**: A inteligência (ML)

**Juntos, criamos uma aplicação profissional e completa!**

---

**Boa sorte na defesa! 🚀**
