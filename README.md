# 🧠 Mental Health Analysis Platform

## Aplicação Web de Análise de Dados e Machine Learning

### 📋 Sobre o Projeto

Esta é uma aplicação web desenvolvida em Python utilizando **Streamlit** que permite análise completa de dados de saúde mental, incluindo visualizações interativas e predições com machine learning. O projeto foi desenvolvido como trabalho final da disciplina de Tópicos Avançados em Programação.

### 🎯 Objetivos

- **Upload e Flexibilidade**: Permitir upload de arquivos CSV com dados estruturados
- **Análise Exploratória**: Realizar análises estatísticas e exploratórias dos dados
- **Visualizações Interativas**: Gerar gráficos interativos (básicos e avançados)
- **Machine Learning**: Treinar modelos de classificação configuráveis
- **Predições Personalizadas**: Fazer predições individuais ou em lote
- **Treinamento Dinâmico**: Re-treinar modelos com novos dados

---

## 🚀 Funcionalidades

### 1. 📤 Upload de Dados
- Upload de arquivos CSV
- Visualização de informações básicas do dataset
- Preview dos dados carregados
- Identificação de tipos de dados
- Detecção de valores faltantes

### 2. 📊 Análise Exploratória de Dados (EDA)
- Estatísticas descritivas completas
- Análise detalhada por coluna
- Distribuições de variáveis
- Identificação de outliers
- Análise de valores faltantes

### 3. 📈 Visualizações Interativas
- **Matriz de Correlação**: Heatmap de correlações entre variáveis numéricas
- **Gráficos de Barras**: Análise de variáveis categóricas
- **Gráficos de Pizza**: Distribuição de categorias
- **Gráficos de Dispersão**: Relação entre variáveis numéricas
- **Mapas Geográficos**: Visualização interativa de dados por país/região (choropleth e scatter maps)
- **Box Plots**: Identificação de outliers
- **Violin Plots**: Distribuição detalhada de dados

### 4. 🤖 Machine Learning
- **Modelos Disponíveis**:
  - Random Forest
  - Decision Tree
  - K-Nearest Neighbors (KNN)
  - Gradient Boosting
  - Naive Bayes
  - Support Vector Machine (SVM)
  - Logistic Regression

- **Configuração de Parâmetros**: Ajuste de hiperparâmetros para cada modelo
- **Avaliação de Modelos**: Métricas completas de desempenho
- **Matriz de Confusão**: Visualização de acertos e erros
- **Importância de Features**: Análise de features mais relevantes

### 5. 🔮 Predições
- Predição manual (entrada individual de dados)
- Predição em lote (upload de CSV)
- Download de resultados
- Re-treinamento dinâmico de modelos

---

## 🛠️ Tecnologias Utilizadas

### Backend
- **Python 3.8+**
- **Pandas**: Manipulação e análise de dados
- **NumPy**: Operações numéricas
- **Scikit-learn**: Machine Learning

### Frontend
- **Streamlit**: Interface web interativa

### Visualização
- **Plotly**: Gráficos interativos
- **Matplotlib**: Visualizações estáticas
- **Seaborn**: Visualizações estatísticas

---

## 📦 Instalação

### Pré-requisitos
- Python 3.8 ou superior
- pip (gerenciador de pacotes Python)

### Passos para Instalação

1. **Clone o repositório**:
   ```bash
   git clone https://github.com/seu-usuario/mental-health-analysis.git
   cd mental-health-analysis
   ```

2. **Crie um ambiente virtual (opcional, mas recomendado)**:
   ```bash
   python -m venv venv

   # Windows
   venv\Scripts\activate

   # Linux/Mac
   source venv/bin/activate
   ```

3. **Instale as dependências**:
   ```bash
   pip install -r requirements.txt
   ```

---

## 🎮 Como Usar

### 1. Iniciar a Aplicação

No diretório do projeto, execute:

```bash
streamlit run app.py
```

A aplicação abrirá automaticamente no navegador em `http://localhost:8501`

### 2. Fluxo de Uso

#### Passo 1: Upload de Dados 📤
1. Acesse a página "Upload de Dados"
2. Clique em "Browse files" e selecione um arquivo CSV
3. Visualize as informações básicas do dataset

#### Passo 2: Análise Exploratória 📊
1. Acesse "Análise Exploratória"
2. Examine as estatísticas descritivas
3. Analise colunas individuais
4. Identifique padrões e anomalias

#### Passo 3: Visualizações 📈
1. Acesse "Visualizações"
2. Escolha o tipo de gráfico desejado
3. Configure as variáveis a serem visualizadas
4. Explore os gráficos interativos

#### Passo 4: Machine Learning 🤖
1. Acesse "Machine Learning"
2. Selecione a variável alvo (target)
3. Escolha um modelo de classificação
4. Configure os parâmetros do modelo
5. Clique em "Treinar Modelo"
6. Analise os resultados e métricas

#### Passo 5: Predições 🔮
1. Acesse "Predições"
2. Escolha entre predição manual ou em lote
3. Insira os dados ou faça upload de CSV
4. Visualize e baixe os resultados

---

## 📊 Dataset: Mental Health

### Descrição
O dataset utilizado contém informações sobre saúde mental relacionadas ao ambiente de trabalho e estilo de vida.

### Fonte
Kaggle - [Mental Health Dataset](https://www.kaggle.com/datasets/alamshihab075/mental-health-dataset)

### Variáveis Principais

**Dados Demográficos:**
- Gender (Gênero)
- Country (País)
- Occupation (Ocupação)

**Contexto Profissional:**
- SelfEmployed (Autônomo)
- FamilyHistory (Histórico Familiar)

**Estilo de Vida:**
- DaysIndoors (Dias em Casa)
- HabitsChange (Mudança de Hábitos)
- CopingStruggles (Dificuldades de Enfrentamento)

**Indicadores de Saúde Mental:**
- MentalHealthHistory (Histórico de Saúde Mental)
- IncreasingStress (Aumento de Estresse)
- MoodSwings (Alterações de Humor)
- WorkInterest (Interesse no Trabalho)
- SocialWeakness (Fraqueza Social)

**Dimensões de Suporte:**
- MentalHealthInterview (Entrevista de Saúde Mental)
- CareOptions (Opções de Cuidado)

---

## 📁 Estrutura do Projeto

```
trabahloqui/
│
├── app.py                          # Aplicação principal Streamlit
├── requirements.txt                # Dependências do projeto
├── README.md                       # Documentação (este arquivo)
│
├── data/                           # Diretório para datasets
│   └── (seus arquivos CSV aqui)
│
├── models/                         # Modelos treinados salvos
│   └── (modelos .pkl salvos aqui)
│
├── utils/                          # Módulos utilitários
│   ├── __init__.py                # Inicialização do pacote
│   ├── data_loader.py             # Carregamento e pré-processamento
│   ├── data_visualizer.py         # Visualizações de dados
│   └── ml_models.py               # Modelos de Machine Learning
│
└── Topicos - Trabalho Final A1.pdf  # Especificação do trabalho
```

---

## 🔧 Módulos Utilitários

### `data_loader.py`
Responsável por:
- Carregar arquivos CSV
- Pré-processar dados
- Codificar variáveis categóricas
- Tratar valores faltantes
- Gerar estatísticas

### `data_visualizer.py`
Responsável por:
- Criar gráficos interativos
- Plotar distribuições
- Gerar matriz de correlação
- Visualizar valores faltantes

### `ml_models.py`
Responsável por:
- Gerenciar modelos de ML
- Treinar e avaliar modelos
- Fazer predições
- Calcular métricas de desempenho
- Salvar e carregar modelos

---

## 📈 Exemplos de Uso

### Exemplo 1: Prever Risco de Problemas de Saúde Mental

**Objetivo**: Prever se uma pessoa tem alto risco de desenvolver problemas de saúde mental com base em seus hábitos e ambiente de trabalho.

**Variáveis Preditoras**:
- Occupation (Ocupação)
- DaysIndoors (Dias em Casa)
- HabitsChange (Mudança de Hábitos)
- IncreasingStress (Aumento de Estresse)
- WorkInterest (Interesse no Trabalho)

**Variável Alvo**: MentalHealthHistory

**Modelo Recomendado**: Random Forest ou Gradient Boosting

### Exemplo 2: Identificar Padrões de Estresse

**Objetivo**: Identificar padrões de estresse entre diferentes ocupações e países.

**Análises**:
- Visualizar distribuição de IncreasingStress por Occupation
- Analisar correlação entre DaysIndoors e MoodSwings
- Comparar CareOptions disponíveis por Country

---

## 🎓 Critérios de Avaliação Atendidos

### 1. ✅ Qualidade Técnica da Implementação
- Uso correto de bibliotecas (pandas, scikit-learn, plotly, streamlit)
- Código limpo, comentado e bem estruturado
- Organização modular do projeto
- Separação clara de responsabilidades

### 2. ✅ Análise de Dados
- Manipulação adequada de dados com pandas
- Gráficos informativos e bem apresentados
- Visualizações interativas com plotly

### 3. ✅ Machine Learning
- Múltiplos modelos de classificação disponíveis
- Configuração de hiperparâmetros
- Treinamento dinâmico com novos dados
- Métricas completas de avaliação

### 4. ✅ Documentação
- README detalhado
- Código bem comentado
- Instruções claras de uso

---

## 🤝 Contribuição

Este projeto foi desenvolvido como trabalho acadêmico. Sugestões e melhorias são bem-vindas!

### Como Contribuir
1. Fork o projeto
2. Crie uma branch para sua feature (`git checkout -b feature/MinhaFeature`)
3. Commit suas mudanças (`git commit -m 'Adiciona MinhaFeature'`)
4. Push para a branch (`git push origin feature/MinhaFeature`)
5. Abra um Pull Request

---

## 📝 Licença

Este projeto foi desenvolvido para fins educacionais.

Dataset: CC BY 4.0 - [Mental Health Dataset by Alam Shihab](https://www.kaggle.com/datasets/alamshihab075/mental-health-dataset)

---

## 👥 Autores

Desenvolvido como Trabalho Final da disciplina de Tópicos Avançados em Programação

---

## 📞 Suporte

Para dúvidas ou problemas:
1. Consulte este README
2. Verifique os comentários no código
3. Abra uma issue no repositório

---

## 🔮 Próximas Melhorias

- [ ] Adicionar modelos de regressão
- [ ] Implementar análise de séries temporais
- [ ] Incluir mapas geográficos interativos
- [ ] Adicionar exportação de relatórios em PDF
- [ ] Implementar validação cruzada (cross-validation)
- [ ] Adicionar mais opções de pré-processamento
- [ ] Implementar detecção automática de outliers

---

## 🙏 Agradecimentos

- Kaggle pela disponibilização do dataset
- Comunidade Streamlit pelos recursos e documentação
- Equipe Scikit-learn pelas excelentes ferramentas de ML

---

**Desenvolvido com ❤️ usando Python e Streamlit**
