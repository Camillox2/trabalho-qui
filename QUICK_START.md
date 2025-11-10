# 🚀 Guia Rápido de Início

## Mental Health Analysis Platform - Quick Start

---

## ⚡ Em 3 Passos

### 1️⃣ Instalar Dependências

```bash
pip install -r requirements.txt
```

### 2️⃣ Gerar Dados de Exemplo (Opcional)

Se você não tem o dataset do Kaggle:

```bash
python generate_sample_data.py
```

### 3️⃣ Executar a Aplicação

```bash
streamlit run app.py
```

**Pronto!** A aplicação abrirá em `http://localhost:8501`

---

## 📊 Fluxo de Uso Rápido

### Upload de Dados
1. Clique em **"📤 Upload de Dados"** no menu lateral
2. Faça upload do CSV gerado (`data/sample_mental_health_data.csv`)
3. Visualize as informações básicas

### Análise Rápida
1. Vá para **"📊 Análise Exploratória"**
2. Explore as estatísticas descritivas
3. Selecione colunas para análise detalhada

### Visualizações
1. Acesse **"📈 Visualizações"**
2. Escolha "Matriz de Correlação" para ver relações
3. Experimente diferentes tipos de gráficos

### Machine Learning
1. Vá para **"🤖 Machine Learning"**
2. Selecione `NeedSupport` como variável alvo
3. Escolha `Random Forest` como modelo
4. Clique em **"Treinar Modelo"**
5. Analise os resultados!

### Fazer Predições
1. Acesse **"🔮 Predições"**
2. Insira valores manualmente ou faça upload de novo CSV
3. Visualize as predições

---

## 🎯 Funcionalidades Principais

| Funcionalidade | Descrição | Página |
|---------------|-----------|---------|
| 📤 Upload | Carregar arquivos CSV | Upload de Dados |
| 📊 EDA | Estatísticas e análises | Análise Exploratória |
| 📈 Visualizações | Gráficos interativos | Visualizações |
| 🤖 ML | Treinar modelos | Machine Learning |
| 🔮 Predições | Fazer predições | Predições |

---

## 💡 Dicas Rápidas

### Para Melhor Performance
- Use datasets com até 10.000 linhas para análise rápida
- Gráficos interativos podem ser lentos com muitos dados
- Salve seus modelos treinados para uso futuro

### Modelos Recomendados por Cenário

**Dataset Pequeno (< 1000 linhas)**
- Decision Tree
- K-Nearest Neighbors

**Dataset Médio (1000-10000 linhas)**
- Random Forest
- Logistic Regression

**Dataset Grande (> 10000 linhas)**
- Gradient Boosting
- SVM (cuidado: pode ser lento)

### Parâmetros Iniciais Recomendados

**Random Forest**
- n_estimators: 100
- max_depth: 10
- min_samples_split: 2

**Decision Tree**
- max_depth: 10
- min_samples_split: 2

**KNN**
- n_neighbors: 5
- weights: uniform

---

## 🔍 Exemplo Completo

### Cenário: Prever quem precisa de suporte

```bash
# 1. Gerar dados
python generate_sample_data.py

# 2. Executar app
streamlit run app.py

# 3. No navegador:
#    - Upload: data/sample_mental_health_data.csv
#    - ML > Target: NeedSupport
#    - ML > Modelo: Random Forest
#    - Treinar e avaliar!
```

---

## ❓ Problemas Comuns

### "Module not found"
```bash
pip install -r requirements.txt
```

### "Port already in use"
```bash
streamlit run app.py --server.port 8502
```

### "No data loaded"
Faça upload de um CSV na página "Upload de Dados" primeiro!

---

## 📚 Próximos Passos

Após dominar o básico:

1. ✅ Experimente diferentes modelos
2. ✅ Ajuste hiperparâmetros
3. ✅ Compare métricas de performance
4. ✅ Faça predições em lote
5. ✅ Salve seus melhores modelos

---

## 🆘 Precisa de Ajuda?

- 📖 Leia o [README.md](README.md) completo
- 📦 Veja o [INSTALL.md](INSTALL.md) para instalação detalhada
- 🐛 Reporte bugs no GitHub Issues

---

**🎉 Divirta-se explorando os dados!**
