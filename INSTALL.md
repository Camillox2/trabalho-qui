# 📦 Guia de Instalação e Execução

## Mental Health Analysis Platform

---

## ⚡ Instalação Rápida

### Windows

```bash
# 1. Clone o repositório
git clone https://github.com/seu-usuario/mental-health-analysis.git
cd mental-health-analysis

# 2. Crie um ambiente virtual
python -m venv venv

# 3. Ative o ambiente virtual
venv\Scripts\activate

# 4. Instale as dependências
pip install -r requirements.txt

# 5. Execute a aplicação
streamlit run app.py
```

### Linux/Mac

```bash
# 1. Clone o repositório
git clone https://github.com/seu-usuario/mental-health-analysis.git
cd mental-health-analysis

# 2. Crie um ambiente virtual
python3 -m venv venv

# 3. Ative o ambiente virtual
source venv/bin/activate

# 4. Instale as dependências
pip install -r requirements.txt

# 5. Execute a aplicação
streamlit run app.py
```

---

## 🔧 Instalação Detalhada

### Pré-requisitos

Antes de começar, certifique-se de ter instalado:

- **Python 3.8 ou superior**: [Download Python](https://www.python.org/downloads/)
- **pip**: Gerenciador de pacotes Python (geralmente vem com Python)
- **Git**: [Download Git](https://git-scm.com/downloads)

### Verificar Instalações

```bash
# Verificar Python
python --version
# ou
python3 --version

# Verificar pip
pip --version

# Verificar Git
git --version
```

---

## 📥 Obtendo o Dataset

### Opção 1: Download Manual do Kaggle

1. Acesse: https://www.kaggle.com/datasets/alamshihab075/mental-health-dataset
2. Clique em "Download"
3. Extraia o arquivo ZIP
4. Coloque o arquivo CSV na pasta `data/` do projeto

### Opção 2: Usar API do Kaggle

```bash
# 1. Instale a API do Kaggle
pip install kaggle

# 2. Configure suas credenciais
# Baixe kaggle.json de https://www.kaggle.com/settings
# Coloque em:
# Windows: C:\Users\<Usuario>\.kaggle\kaggle.json
# Linux/Mac: ~/.kaggle/kaggle.json

# 3. Baixe o dataset
kaggle datasets download -d alamshihab075/mental-health-dataset

# 4. Extraia e mova para a pasta data/
```

---

## 🚀 Executando a Aplicação

### Modo Normal

```bash
streamlit run app.py
```

A aplicação será aberta automaticamente em: `http://localhost:8501`

### Modo Desenvolvimento

```bash
streamlit run app.py --server.runOnSave true
```

A aplicação recarregará automaticamente quando você salvar alterações no código.

### Especificar Porta

```bash
streamlit run app.py --server.port 8502
```

### Modo Headless (sem abrir navegador)

```bash
streamlit run app.py --server.headless true
```

---

## 🐛 Solução de Problemas

### Problema: ModuleNotFoundError

**Erro**: `ModuleNotFoundError: No module named 'streamlit'`

**Solução**:
```bash
# Certifique-se de que o ambiente virtual está ativado
# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate

# Reinstale as dependências
pip install -r requirements.txt
```

### Problema: Porta já em uso

**Erro**: `Port 8501 is already in use`

**Solução**:
```bash
# Use uma porta diferente
streamlit run app.py --server.port 8502
```

### Problema: Permissão negada (Linux/Mac)

**Erro**: `Permission denied`

**Solução**:
```bash
# Use python3 explicitamente
python3 -m streamlit run app.py
```

### Problema: Erro de encoding (Windows)

**Erro**: `UnicodeDecodeError`

**Solução**:
```bash
# Configure a variável de ambiente
set PYTHONIOENCODING=utf-8
streamlit run app.py
```

---

## 📦 Dependências

O projeto utiliza as seguintes bibliotecas principais:

- **streamlit**: Interface web
- **pandas**: Manipulação de dados
- **numpy**: Operações numéricas
- **scikit-learn**: Machine learning
- **plotly**: Visualizações interativas
- **matplotlib**: Gráficos estáticos
- **seaborn**: Visualizações estatísticas
- **joblib**: Persistência de modelos

### Verificar Dependências Instaladas

```bash
pip list
```

### Atualizar Dependências

```bash
pip install --upgrade -r requirements.txt
```

---

## 🧪 Testando a Instalação

### Teste 1: Importar Módulos

```bash
python -c "import streamlit; import pandas; import sklearn; print('✅ Todas as bibliotecas importadas com sucesso!')"
```

### Teste 2: Verificar Estrutura do Projeto

```bash
# Windows
dir

# Linux/Mac
ls -la
```

Você deve ver:
- `app.py`
- `requirements.txt`
- `README.md`
- `utils/` (pasta)
- `data/` (pasta)
- `models/` (pasta)

### Teste 3: Executar em Modo de Teste

```bash
streamlit run app.py --server.headless true
```

Se não houver erros, a instalação foi bem-sucedida!

---

## 🔄 Atualizando o Projeto

```bash
# 1. Baixe as últimas alterações
git pull origin main

# 2. Atualize as dependências
pip install --upgrade -r requirements.txt

# 3. Execute a aplicação
streamlit run app.py
```

---

## 🗑️ Desinstalação

### Remover Ambiente Virtual

```bash
# Windows
rmdir /s venv

# Linux/Mac
rm -rf venv
```

### Remover Projeto Completo

```bash
# Navegue para o diretório pai
cd ..

# Windows
rmdir /s mental-health-analysis

# Linux/Mac
rm -rf mental-health-analysis
```

---

## 💡 Dicas

1. **Use ambiente virtual**: Sempre use um ambiente virtual para isolar as dependências do projeto

2. **Mantenha Python atualizado**: Use Python 3.8 ou superior para melhor compatibilidade

3. **Cache do Streamlit**: O Streamlit usa cache para melhorar performance. Se encontrar comportamentos estranhos, limpe o cache:
   ```bash
   streamlit cache clear
   ```

4. **Reinicie o servidor**: Após grandes alterações, reinicie o servidor Streamlit (Ctrl+C e execute novamente)

5. **Verifique logs**: Se houver erros, verifique o terminal para mensagens detalhadas

---

## 📞 Suporte Adicional

Se encontrar problemas não listados aqui:

1. Verifique a documentação do Streamlit: https://docs.streamlit.io/
2. Consulte o README.md do projeto
3. Abra uma issue no repositório do GitHub
4. Verifique os logs de erro no terminal

---

**✅ Instalação Completa! Aproveite a aplicação!**
