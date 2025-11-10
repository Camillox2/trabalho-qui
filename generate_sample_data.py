"""
Script para gerar dados de exemplo para teste da aplicação.
Execute este script se você não tiver o dataset original do Kaggle.
"""

import pandas as pd
import numpy as np
from pathlib import Path
import sys

# Configurar encoding para UTF-8
if sys.platform == 'win32':
    import codecs
    sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer, 'strict')
    sys.stderr = codecs.getwriter('utf-8')(sys.stderr.buffer, 'strict')


def generate_sample_mental_health_data(n_samples=1000):
    """
    Gera dados de exemplo simulando o dataset de Mental Health.

    Args:
        n_samples: Número de amostras a gerar

    Returns:
        DataFrame com dados simulados
    """
    np.random.seed(42)

    # Definir opções para variáveis categóricas
    genders = ['Male', 'Female', 'Non-binary', 'Prefer not to say']
    countries = ['United States', 'United Kingdom', 'Canada', 'Australia', 'Germany', 'India', 'Brazil']
    occupations = ['Software Engineer', 'Teacher', 'Healthcare Worker', 'Student',
                   'Business Analyst', 'Designer', 'Manager', 'Sales']
    yes_no = ['Yes', 'No']
    mood_levels = ['Low', 'Medium', 'High', 'Very High']

    # Gerar dados
    data = {
        # Demográficos
        'Gender': np.random.choice(genders, n_samples),
        'Country': np.random.choice(countries, n_samples),
        'Occupation': np.random.choice(occupations, n_samples),

        # Contexto profissional
        'SelfEmployed': np.random.choice(yes_no, n_samples),
        'FamilyHistory': np.random.choice(yes_no, n_samples),

        # Estilo de vida
        'DaysIndoors': np.random.randint(0, 8, n_samples),
        'HabitsChange': np.random.choice(yes_no, n_samples),
        'CopingStruggles': np.random.choice(yes_no, n_samples),

        # Indicadores de saúde mental
        'MentalHealthHistory': np.random.choice(yes_no, n_samples),
        'IncreasingStress': np.random.choice(yes_no, n_samples),
        'MoodSwings': np.random.choice(mood_levels, n_samples),
        'WorkInterest': np.random.choice(['Low', 'Medium', 'High'], n_samples),
        'SocialWeakness': np.random.choice(yes_no, n_samples),

        # Suporte
        'MentalHealthInterview': np.random.choice(yes_no, n_samples),
        'CareOptions': np.random.choice(yes_no, n_samples),

        # Variável alvo (target) - adicionada para facilitar ML
        'NeedSupport': np.random.choice(yes_no, n_samples)
    }

    df = pd.DataFrame(data)

    # Adicionar alguns valores faltantes aleatórios
    for col in df.columns:
        if np.random.random() > 0.7:  # 30% de chance de ter valores faltantes
            missing_indices = np.random.choice(df.index, size=int(0.05 * n_samples), replace=False)
            df.loc[missing_indices, col] = np.nan

    return df


def main():
    """Função principal."""
    print("🔄 Gerando dados de exemplo...")

    # Criar pasta data se não existir
    data_dir = Path(__file__).parent / 'data'
    data_dir.mkdir(exist_ok=True)

    # Gerar dados
    df = generate_sample_mental_health_data(n_samples=1000)

    # Salvar CSV
    output_path = data_dir / 'sample_mental_health_data.csv'
    df.to_csv(output_path, index=False)

    print(f"✅ Dados de exemplo gerados com sucesso!")
    print(f"📁 Arquivo salvo em: {output_path}")
    print(f"📊 Número de amostras: {len(df)}")
    print(f"📋 Número de colunas: {len(df.columns)}")
    print(f"\n📝 Primeiras linhas:")
    print(df.head())
    print(f"\n📈 Informações do dataset:")
    print(df.info())


if __name__ == "__main__":
    main()
