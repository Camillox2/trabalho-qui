"""
Módulo para visualização de dados.
"""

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

    def plot_distribution(self, column, plot_type='histogram'):
        """
        Plota distribuição de uma coluna.

        Args:
            column: Nome da coluna
            plot_type: Tipo de gráfico ('histogram', 'box', 'violin')

        Returns:
            Figura matplotlib ou plotly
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
                labels={'x': column, 'y': 'Frequência'},
                color_discrete_sequence=['#636EFA']
            )

        fig.update_layout(template='plotly_white', height=500)
        return fig

    def plot_correlation_heatmap(self):
        """
        Cria heatmap de correlação para variáveis numéricas.

        Returns:
            Figura plotly
        """
        numeric_data = self.data.select_dtypes(include=[np.number])

        if numeric_data.shape[1] < 2:
            raise ValueError("Não há colunas numéricas suficientes para correlação")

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

    def plot_categorical_counts(self, column, top_n=10):
        """
        Plota contagem de categorias.

        Args:
            column: Nome da coluna categórica
            top_n: Número de categorias principais a exibir

        Returns:
            Figura plotly
        """
        if column not in self.data.columns:
            raise ValueError(f"Coluna '{column}' não encontrada")

        value_counts = self.data[column].value_counts().head(top_n)

        fig = px.bar(
            x=value_counts.index,
            y=value_counts.values,
            title=f'Top {top_n} - {column}',
            labels={'x': column, 'y': 'Frequência'},
            text=value_counts.values,
            color_discrete_sequence=['#AB63FA']
        )

        fig.update_traces(textposition='outside')
        fig.update_layout(template='plotly_white', height=500)

        return fig

    def plot_pie_chart(self, column, top_n=8):
        """
        Cria gráfico de pizza.

        Args:
            column: Nome da coluna
            top_n: Número de categorias a exibir

        Returns:
            Figura plotly
        """
        if column not in self.data.columns:
            raise ValueError(f"Coluna '{column}' não encontrada")

        value_counts = self.data[column].value_counts().head(top_n)

        fig = px.pie(
            values=value_counts.values,
            names=value_counts.index,
            title=f'Distribuição de {column}',
            hole=0.3
        )

        fig.update_layout(template='plotly_white', height=500)
        return fig

    def plot_scatter(self, x_column, y_column, color_column=None):
        """
        Cria gráfico de dispersão.

        Args:
            x_column: Coluna para eixo X
            y_column: Coluna para eixo Y
            color_column: Coluna para colorir pontos (opcional)

        Returns:
            Figura plotly
        """
        if x_column not in self.data.columns or y_column not in self.data.columns:
            raise ValueError("Colunas não encontradas")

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

    def plot_grouped_bar(self, category_col, value_col, group_col):
        """
        Cria gráfico de barras agrupado.

        Args:
            category_col: Coluna de categoria
            value_col: Coluna de valores
            group_col: Coluna para agrupar

        Returns:
            Figura plotly
        """
        grouped_data = self.data.groupby([category_col, group_col])[value_col].mean().reset_index()

        fig = px.bar(
            grouped_data,
            x=category_col,
            y=value_col,
            color=group_col,
            barmode='group',
            title=f'{value_col} por {category_col} e {group_col}'
        )

        fig.update_layout(template='plotly_white', height=500)
        return fig

    def plot_missing_values(self):
        """
        Visualiza valores faltantes.

        Returns:
            Figura plotly
        """
        missing = self.data.isnull().sum()
        missing = missing[missing > 0].sort_values(ascending=False)

        if len(missing) == 0:
            return None

        fig = px.bar(
            x=missing.index,
            y=missing.values,
            title='Valores Faltantes por Coluna',
            labels={'x': 'Coluna', 'y': 'Número de Valores Faltantes'},
            text=missing.values,
            color_discrete_sequence=['#FFA15A']
        )

        fig.update_traces(textposition='outside')
        fig.update_layout(template='plotly_white', height=500)

        return fig

    def plot_geographic_map(self, location_column, value_column=None, map_type='choropleth'):
        """
        Cria mapa geográfico interativo.

        Args:
            location_column: Coluna com nomes de países/regiões
            value_column: Coluna com valores a visualizar (opcional)
            map_type: Tipo de mapa ('choropleth' ou 'scatter_geo')

        Returns:
            Figura plotly
        """
        if location_column not in self.data.columns:
            raise ValueError(f"Coluna '{location_column}' não encontrada")

        # Agregar dados por localização
        if value_column and value_column in self.data.columns:
            map_data = self.data.groupby(location_column)[value_column].agg(['count', 'mean']).reset_index()
            map_data.columns = [location_column, 'count', 'avg_value']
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
                hover_data={'count': True},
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
                hover_name=location_column,
                title=f'Distribuição Geográfica por {location_column}',
                projection='natural earth'
            )

        fig.update_layout(
            template='plotly_white',
            height=600,
            geo=dict(showframe=False, showcoastlines=True)
        )

        return fig
