"""
Aplicação Web de Análise de Dados e Machine Learning
Desenvolvido para análise de dados de Saúde Mental
"""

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
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    </style>
""", unsafe_allow_html=True)


def initialize_session_state():
    """Inicializa variáveis de sessão."""
    if 'data_loader' not in st.session_state:
        st.session_state.data_loader = DataLoader()
    if 'ml_manager' not in st.session_state:
        st.session_state.ml_manager = MLModelManager()
    if 'data_loaded' not in st.session_state:
        st.session_state.data_loaded = False


def main():
    """Função principal da aplicação."""
    initialize_session_state()

    # Header
    st.markdown('<h1 class="main-header">🧠 Mental Health Analysis Platform</h1>', unsafe_allow_html=True)
    st.markdown("---")

    # Sidebar - Navegação
    st.sidebar.title("📋 Menu de Navegação")
    page = st.sidebar.radio(
        "Selecione uma página:",
        ["🏠 Home", "📤 Upload de Dados", "📊 Análise Exploratória",
         "📈 Visualizações", "🤖 Machine Learning", "🔮 Predições"]
    )

    # Páginas
    if page == "🏠 Home":
        show_home()
    elif page == "📤 Upload de Dados":
        show_upload_page()
    elif page == "📊 Análise Exploratória":
        show_eda_page()
    elif page == "📈 Visualizações":
        show_visualization_page()
    elif page == "🤖 Machine Learning":
        show_ml_page()
    elif page == "🔮 Predições":
        show_prediction_page()


def show_home():
    """Página inicial."""
    st.markdown('<h2 class="sub-header">Bem-vindo à Plataforma de Análise de Saúde Mental</h2>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        ### 🎯 Sobre o Projeto

        Esta aplicação web foi desenvolvida para análise de dados relacionados à saúde mental,
        permitindo:

        - 📤 **Upload flexível** de arquivos CSV
        - 📊 **Análise exploratória** completa dos dados
        - 📈 **Visualizações interativas** avançadas
        - 🤖 **Machine Learning** com modelos configuráveis
        - 🔮 **Predições personalizadas** em tempo real
        - 🔄 **Treinamento dinâmico** de modelos

        ### 📝 Dataset: Mental Health

        O dataset utilizado contém informações sobre:
        - **Dados demográficos**: Gênero, País, Ocupação
        - **Contexto profissional**: Tipo de emprego, Histórico familiar
        - **Estilo de vida**: Dias em casa, Mudanças de hábitos
        - **Indicadores de saúde mental**: Estresse, Alterações de humor, Interesse no trabalho
        - **Suporte**: Entrevistas, Opções de cuidado
        """)

    with col2:
        st.markdown("""
        ### 🚀 Como Usar

        **1. Upload de Dados** 📤
        - Faça upload do seu arquivo CSV
        - Visualize informações básicas do dataset

        **2. Análise Exploratória** 📊
        - Examine estatísticas descritivas
        - Identifique valores faltantes
        - Explore distribuições de variáveis

        **3. Visualizações** 📈
        - Crie gráficos interativos
        - Analise correlações
        - Explore relações entre variáveis

        **4. Machine Learning** 🤖
        - Escolha um modelo de classificação
        - Configure parâmetros
        - Treine e avalie o modelo

        **5. Predições** 🔮
        - Faça predições personalizadas
        - Re-treine modelos com novos dados

        ---

        ### 📚 Tecnologias Utilizadas

        - **Frontend**: Streamlit
        - **Análise de Dados**: Pandas, NumPy
        - **Visualização**: Plotly, Matplotlib, Seaborn
        - **Machine Learning**: Scikit-learn
        """)

    # Informações do dataset se carregado
    if st.session_state.data_loaded:
        st.markdown("---")
        st.success("✅ Dataset carregado com sucesso!")

        data_info = st.session_state.data_loader.get_data_info()

        col1, col2, col3, col4 = st.columns(4)
        col1.metric("📝 Linhas", f"{data_info['n_rows']:,}")
        col2.metric("📋 Colunas", data_info['n_columns'])
        col3.metric("💾 Tamanho", f"{data_info['memory_usage']:.2f} MB")
        col4.metric("❌ Valores Faltantes", sum(data_info['missing_values'].values()))


def show_upload_page():
    """Página de upload de dados."""
    st.markdown('<h2 class="sub-header">📤 Upload de Dados</h2>', unsafe_allow_html=True)

    st.markdown("""
    ### Instruções:
    - Faça upload de um arquivo CSV com dados estruturados
    - O arquivo deve conter colunas consistentes
    - A aplicação é flexível para diferentes datasets com as mesmas estruturas
    """)

    uploaded_file = st.file_uploader(
        "Escolha um arquivo CSV",
        type=['csv'],
        help="Selecione um arquivo CSV para análise"
    )

    if uploaded_file is not None:
        try:
            # Carregar dados
            with st.spinner("Carregando dados..."):
                data = st.session_state.data_loader.load_csv(uploaded_file)
                st.session_state.data_loaded = True

            st.success(f"✅ Arquivo carregado com sucesso: {uploaded_file.name}")

            # Informações do dataset
            st.markdown("---")
            st.markdown("### 📋 Informações do Dataset")

            data_info = st.session_state.data_loader.get_data_info()

            col1, col2, col3, col4 = st.columns(4)
            col1.metric("Número de Linhas", f"{data_info['n_rows']:,}")
            col2.metric("Número de Colunas", data_info['n_columns'])
            col3.metric("Tamanho em Memória", f"{data_info['memory_usage']:.2f} MB")
            col4.metric("Valores Faltantes", sum(data_info['missing_values'].values()))

            # Preview dos dados
            st.markdown("---")
            st.markdown("### 👀 Preview dos Dados")

            col1, col2 = st.columns([3, 1])
            with col2:
                n_rows = st.slider("Número de linhas", 5, 50, 10)

            st.dataframe(data.head(n_rows), use_container_width=True)

            # Tipos de dados
            st.markdown("---")
            st.markdown("### 🔢 Tipos de Dados")

            col_types = st.session_state.data_loader.get_column_types()

            col1, col2 = st.columns(2)
            with col1:
                st.markdown("**Colunas Numéricas:**")
                st.write(col_types['numeric'])

            with col2:
                st.markdown("**Colunas Categóricas:**")
                st.write(col_types['categorical'])

            # Valores faltantes
            if sum(data_info['missing_values'].values()) > 0:
                st.markdown("---")
                st.markdown("### ❌ Valores Faltantes")

                missing_df = pd.DataFrame({
                    'Coluna': list(data_info['missing_values'].keys()),
                    'Valores Faltantes': list(data_info['missing_values'].values())
                })
                missing_df = missing_df[missing_df['Valores Faltantes'] > 0].sort_values('Valores Faltantes', ascending=False)

                if not missing_df.empty:
                    st.dataframe(missing_df, use_container_width=True)

        except Exception as e:
            st.error(f"❌ Erro ao carregar arquivo: {str(e)}")
    else:
        st.info("👆 Por favor, faça upload de um arquivo CSV para começar a análise.")


def show_eda_page():
    """Página de análise exploratória."""
    st.markdown('<h2 class="sub-header">📊 Análise Exploratória de Dados</h2>', unsafe_allow_html=True)

    if not st.session_state.data_loaded:
        st.warning("⚠️ Por favor, faça upload de um arquivo CSV na página 'Upload de Dados'.")
        return

    data = st.session_state.data_loader.data

    # Estatísticas descritivas
    st.markdown("### 📈 Estatísticas Descritivas")

    statistics = st.session_state.data_loader.get_statistics()
    st.dataframe(statistics, use_container_width=True)

    # Análise por coluna
    st.markdown("---")
    st.markdown("### 🔍 Análise Detalhada por Coluna")

    selected_column = st.selectbox(
        "Selecione uma coluna para análise:",
        data.columns.tolist()
    )

    if selected_column:
        col1, col2 = st.columns([2, 1])

        with col1:
            # Distribuição
            visualizer = DataVisualizer(data)

            if data[selected_column].dtype in ['int64', 'float64']:
                plot_type = st.radio(
                    "Tipo de visualização:",
                    ['histogram', 'box', 'violin'],
                    horizontal=True
                )
            else:
                plot_type = 'histogram'

            fig = visualizer.plot_distribution(selected_column, plot_type)
            st.plotly_chart(fig, use_container_width=True)

        with col2:
            st.markdown("**Informações da Coluna:**")
            st.write(f"**Tipo:** {data[selected_column].dtype}")
            st.write(f"**Valores únicos:** {data[selected_column].nunique()}")
            st.write(f"**Valores faltantes:** {data[selected_column].isnull().sum()}")

            if data[selected_column].dtype in ['int64', 'float64']:
                st.write(f"**Média:** {data[selected_column].mean():.2f}")
                st.write(f"**Mediana:** {data[selected_column].median():.2f}")
                st.write(f"**Desvio Padrão:** {data[selected_column].std():.2f}")
                st.write(f"**Mínimo:** {data[selected_column].min():.2f}")
                st.write(f"**Máximo:** {data[selected_column].max():.2f}")
            else:
                st.write("**Valores mais frequentes:**")
                top_values = data[selected_column].value_counts().head(5)
                for val, count in top_values.items():
                    st.write(f"- {val}: {count}")


def show_visualization_page():
    """Página de visualizações."""
    st.markdown('<h2 class="sub-header">📈 Visualizações Interativas</h2>', unsafe_allow_html=True)

    if not st.session_state.data_loaded:
        st.warning("⚠️ Por favor, faça upload de um arquivo CSV na página 'Upload de Dados'.")
        return

    data = st.session_state.data_loader.data
    visualizer = DataVisualizer(data)

    # Tipo de visualização
    viz_type = st.selectbox(
        "Selecione o tipo de visualização:",
        ["Matriz de Correlação", "Gráfico de Barras", "Gráfico de Pizza",
         "Gráfico de Dispersão", "Mapa Geográfico", "Valores Faltantes"]
    )

    st.markdown("---")

    if viz_type == "Matriz de Correlação":
        st.markdown("### 🔥 Matriz de Correlação")
        st.markdown("Visualize as correlações entre variáveis numéricas do dataset.")

        try:
            fig = visualizer.plot_correlation_heatmap()
            st.plotly_chart(fig, use_container_width=True)
        except Exception as e:
            st.error(f"Erro ao criar matriz de correlação: {str(e)}")

    elif viz_type == "Gráfico de Barras":
        st.markdown("### 📊 Gráfico de Barras")

        col_types = st.session_state.data_loader.get_column_types()
        categorical_cols = col_types['categorical']

        if not categorical_cols:
            st.warning("Não há colunas categóricas disponíveis.")
        else:
            selected_col = st.selectbox("Selecione uma coluna categórica:", categorical_cols)
            top_n = st.slider("Número de categorias principais:", 5, 20, 10)

            fig = visualizer.plot_categorical_counts(selected_col, top_n)
            st.plotly_chart(fig, use_container_width=True)

    elif viz_type == "Gráfico de Pizza":
        st.markdown("### 🥧 Gráfico de Pizza")

        col_types = st.session_state.data_loader.get_column_types()
        categorical_cols = col_types['categorical']

        if not categorical_cols:
            st.warning("Não há colunas categóricas disponíveis.")
        else:
            selected_col = st.selectbox("Selecione uma coluna categórica:", categorical_cols)
            top_n = st.slider("Número de categorias:", 3, 10, 6)

            fig = visualizer.plot_pie_chart(selected_col, top_n)
            st.plotly_chart(fig, use_container_width=True)

    elif viz_type == "Gráfico de Dispersão":
        st.markdown("### 🎯 Gráfico de Dispersão")

        col_types = st.session_state.data_loader.get_column_types()
        numeric_cols = col_types['numeric']

        if len(numeric_cols) < 2:
            st.warning("São necessárias pelo menos 2 colunas numéricas.")
        else:
            col1, col2 = st.columns(2)
            with col1:
                x_col = st.selectbox("Eixo X:", numeric_cols, key='x')
            with col2:
                y_col = st.selectbox("Eixo Y:", numeric_cols, key='y')

            color_col = st.selectbox("Colorir por (opcional):", [None] + data.columns.tolist())

            fig = visualizer.plot_scatter(x_col, y_col, color_col)
            st.plotly_chart(fig, use_container_width=True)

    elif viz_type == "Mapa Geográfico":
        st.markdown("### 🗺️ Mapa Geográfico")
        st.markdown("Visualize a distribuição geográfica dos dados em um mapa interativo.")

        col_types = st.session_state.data_loader.get_column_types()
        categorical_cols = col_types['categorical']

        # Procurar colunas que podem conter países/regiões
        potential_location_cols = [col for col in categorical_cols
                                   if 'country' in col.lower() or 'pais' in col.lower()
                                   or 'region' in col.lower() or 'city' in col.lower()]

        if not potential_location_cols and categorical_cols:
            potential_location_cols = categorical_cols

        if not potential_location_cols:
            st.warning("Não foram encontradas colunas categóricas que possam representar localizações geográficas.")
        else:
            selected_location = st.selectbox(
                "Selecione a coluna de localização (País/Região):",
                potential_location_cols
            )

            numeric_cols = col_types['numeric']
            value_col = st.selectbox(
                "Selecione uma variável para visualizar (opcional):",
                [None] + numeric_cols
            ) if numeric_cols else None

            map_type = st.radio(
                "Tipo de mapa:",
                ['choropleth', 'scatter_geo'],
                format_func=lambda x: "Mapa Coroplético (países coloridos)" if x == 'choropleth' else "Mapa de Pontos"
            )

            try:
                fig = visualizer.plot_geographic_map(selected_location, value_col, map_type)
                st.plotly_chart(fig, use_container_width=True)

                st.info("💡 Dica: Passe o mouse sobre os países para ver mais detalhes!")
            except Exception as e:
                st.error(f"Erro ao criar mapa geográfico: {str(e)}")
                st.info("Certifique-se de que a coluna selecionada contém nomes de países válidos em inglês (ex: 'United States', 'Brazil', 'Canada').")

    elif viz_type == "Valores Faltantes":
        st.markdown("### ❌ Valores Faltantes")

        fig = visualizer.plot_missing_values()
        if fig:
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.success("✅ Não há valores faltantes no dataset!")


def show_ml_page():
    """Página de Machine Learning."""
    st.markdown('<h2 class="sub-header">🤖 Machine Learning</h2>', unsafe_allow_html=True)

    if not st.session_state.data_loaded:
        st.warning("⚠️ Por favor, faça upload de um arquivo CSV na página 'Upload de Dados'.")
        return

    data = st.session_state.data_loader.data
    ml_manager = st.session_state.ml_manager

    st.markdown("### ⚙️ Configuração do Modelo")

    # Seleção da variável alvo
    col1, col2 = st.columns(2)

    with col1:
        target_column = st.selectbox(
            "Selecione a coluna alvo (target):",
            data.columns.tolist(),
            help="Variável que você deseja prever"
        )

    with col2:
        test_size = st.slider(
            "Proporção de dados para teste:",
            0.1, 0.4, 0.2, 0.05,
            help="Porcentagem dos dados usados para teste"
        )

    # Seleção do modelo
    st.markdown("---")
    st.markdown("### 🎯 Seleção e Configuração do Modelo")

    model_name = st.selectbox(
        "Escolha um modelo de classificação:",
        list(MLModelManager.MODELS.keys())
    )

    # Parâmetros do modelo
    st.markdown("**Parâmetros do Modelo:**")

    model_params = MLModelManager.MODEL_PARAMS[model_name]
    params = {}

    if model_params:
        cols = st.columns(3)
        col_idx = 0

        for param_name, param_config in model_params.items():
            with cols[col_idx % 3]:
                if param_config['type'] == 'slider':
                    params[param_name] = st.slider(
                        param_name,
                        param_config['min'],
                        param_config['max'],
                        param_config['default'],
                        param_config.get('step', 1)
                    )
                elif param_config['type'] == 'select':
                    params[param_name] = st.selectbox(
                        param_name,
                        param_config['options'],
                        index=param_config['options'].index(param_config['default'])
                    )
            col_idx += 1

    # Botão de treinamento
    st.markdown("---")

    if st.button("🚀 Treinar Modelo", type="primary", use_container_width=True):
        try:
            with st.spinner("Preparando dados..."):
                # Preparar dados
                X, y = st.session_state.data_loader.preprocess_data(target_column)
                ml_manager.prepare_data(X, y, test_size=test_size)

            with st.spinner(f"Treinando {model_name}..."):
                # Treinar modelo
                ml_manager.train_model(model_name, **params)

            st.success(f"✅ Modelo {model_name} treinado com sucesso!")

            # Avaliar modelo
            with st.spinner("Avaliando modelo..."):
                metrics = ml_manager.evaluate_model()

            # Exibir métricas
            st.markdown("---")
            st.markdown("### 📊 Resultados do Modelo")

            col1, col2, col3, col4 = st.columns(4)
            col1.metric("Acurácia (Treino)", f"{metrics['train_accuracy']:.2%}")
            col2.metric("Acurácia (Teste)", f"{metrics['test_accuracy']:.2%}")
            col3.metric("Precisão", f"{metrics['precision']:.2%}")
            col4.metric("F1-Score", f"{metrics['f1_score']:.2%}")

            # Matriz de confusão
            st.markdown("---")
            st.markdown("### 🎯 Matriz de Confusão")

            fig = px.imshow(
                metrics['confusion_matrix'],
                text_auto=True,
                color_continuous_scale='Blues',
                labels=dict(x="Predito", y="Real", color="Contagem")
            )
            fig.update_layout(height=500)
            st.plotly_chart(fig, use_container_width=True)

            # Relatório de classificação
            st.markdown("---")
            st.markdown("### 📋 Relatório de Classificação")
            st.text(metrics['classification_report'])

            # Importância das features
            feature_importance = ml_manager.get_feature_importance()
            if feature_importance is not None:
                st.markdown("---")
                st.markdown("### 🎲 Importância das Features")

                fig = px.bar(
                    feature_importance.head(15),
                    x='importance',
                    y='feature',
                    orientation='h',
                    title='Top 15 Features Mais Importantes',
                    labels={'importance': 'Importância', 'feature': 'Feature'}
                )
                fig.update_layout(height=500)
                st.plotly_chart(fig, use_container_width=True)

            # Salvar modelo
            st.markdown("---")
            if st.button("💾 Salvar Modelo"):
                model_path = Path(__file__).parent / 'models' / f'{model_name.replace(" ", "_")}_model.pkl'
                ml_manager.save_model(str(model_path))
                st.success(f"✅ Modelo salvo em: {model_path}")

        except Exception as e:
            st.error(f"❌ Erro ao treinar modelo: {str(e)}")


def show_prediction_page():
    """Página de predições."""
    st.markdown('<h2 class="sub-header">🔮 Predições Personalizadas</h2>', unsafe_allow_html=True)

    if not st.session_state.data_loaded:
        st.warning("⚠️ Por favor, faça upload de um arquivo CSV na página 'Upload de Dados'.")
        return

    ml_manager = st.session_state.ml_manager

    if ml_manager.model is None:
        st.warning("⚠️ Por favor, treine um modelo na página 'Machine Learning' antes de fazer predições.")
        return

    st.markdown(f"### 🤖 Modelo Treinado: {ml_manager.model_name}")

    # Opção 1: Predição manual
    st.markdown("---")
    st.markdown("### ✍️ Predição Manual")

    if ml_manager.feature_names:
        st.markdown("Insira os valores das features para fazer uma predição:")

        input_data = {}
        cols = st.columns(3)

        for idx, feature in enumerate(ml_manager.feature_names):
            with cols[idx % 3]:
                input_data[feature] = st.number_input(
                    feature,
                    value=0.0,
                    key=f"input_{feature}"
                )

        if st.button("🔮 Fazer Predição", type="primary"):
            try:
                # Criar DataFrame com os inputs
                input_df = pd.DataFrame([input_data])

                # Fazer predição
                prediction = ml_manager.predict(input_df)

                st.success(f"✅ Predição: **{prediction[0]}**")
            except Exception as e:
                st.error(f"❌ Erro ao fazer predição: {str(e)}")

    # Opção 2: Predição em lote
    st.markdown("---")
    st.markdown("### 📊 Predição em Lote")

    uploaded_file = st.file_uploader(
        "Faça upload de um CSV para predições em lote:",
        type=['csv'],
        key="prediction_upload"
    )

    if uploaded_file is not None:
        try:
            prediction_data = pd.read_csv(uploaded_file)
            st.write("**Preview dos dados:**")
            st.dataframe(prediction_data.head(), use_container_width=True)

            if st.button("🚀 Fazer Predições em Lote"):
                # Preprocessar dados
                loader = DataLoader()
                loader.data = prediction_data

                # Usar os mesmos label encoders
                loader.label_encoders = st.session_state.data_loader.label_encoders

                X_pred, _ = loader.preprocess_data()

                # Fazer predições
                predictions = ml_manager.predict(X_pred)

                # Adicionar predições ao dataframe
                result_df = prediction_data.copy()
                result_df['Predição'] = predictions

                st.success("✅ Predições realizadas com sucesso!")
                st.dataframe(result_df, use_container_width=True)

                # Download dos resultados
                csv = result_df.to_csv(index=False)
                st.download_button(
                    label="📥 Download dos Resultados",
                    data=csv,
                    file_name="predictions.csv",
                    mime="text/csv"
                )
        except Exception as e:
            st.error(f"❌ Erro ao processar arquivo: {str(e)}")

    # Opção 3: Re-treinar modelo
    st.markdown("---")
    st.markdown("### 🔄 Treinamento Dinâmico")
    st.markdown("Re-treine o modelo com novos dados para manter as predições atualizadas.")

    if st.button("🔄 Re-treinar Modelo com Dados Atuais"):
        st.info("Vá para a página 'Machine Learning' para re-treinar o modelo com os dados atualizados.")


if __name__ == "__main__":
    main()
