# Importa Path para trabalhar com caminhos de arquivos e pastas
# Importa unicodedata para remover acentos dos nomes das colunas
from pathlib import Path
import unicodedata

# Importa a biblioteca Pandas
import pandas as pd


# Define o diretório base do projeto (um nível acima do arquivo atual)
BASE_DIR = Path(__file__).resolve().parents[1]

# Define o caminho do arquivo de entrada (CSV com dados brutos)
INPUT_FILE = BASE_DIR / "data" / "input" / "vendas.csv"
# Define o caminho do arquivo de saída (CSV com dados limpos)
OUTPUT_FILE = BASE_DIR / "data" / "output" / "vendas_limpa.csv"    


# Função que padroniza os nomes das colunas
def normalizar_nome_coluna(nome_coluna):
    # Remove espaços em branco e converte para minúsculas
    nome_coluna = nome_coluna.strip().lower()

    # Normaliza a string removendo acentos e caracteres especiais
    nome_coluna = unicodedata.normalize("NFKD", nome_coluna)
    # Remove os acentos decompostos
    nome_coluna = "".join(
        carac for carac in nome_coluna 
        if not unicodedata.combining(carac)
        )
    
    # Substitui espaços por underscore
    nome_coluna = nome_coluna.replace(" ", "_")
    # Substitui hífens por underscore
    nome_coluna = nome_coluna.replace("-", "_")

    # Retorna o nome da coluna normalizado
    return nome_coluna

# Função principal que executa todo o processo de ETL
def main():
    # Imprime mensagem de início do processo
    print("Iniciando o processo de ETL...")

    # Lê o arquivo CSV e carrega em um DataFrame
    df = pd.read_csv(INPUT_FILE)

    # Normaliza todos os nomes das colunas usando a função normalizar_nome_coluna
    df.columns = [normalizar_nome_coluna(col) for col in df.columns]
    
    # Padroniza nomes de colunas variantes para nomes únicos
    df = df.rename(columns={
        "data": "data_venda",
        "data_da_venda": "data_venda",
        "qtd": "quantidade",
        "qtde": "quantidade",
        "preco": "preco_unitario",
        "valor_unitario": "preco_unitario",
        })
    
    # Define as colunas obrigatórias que devem existir no DataFrame
    colunas_obrigatórias = ["data_venda", "quantidade", "preco_unitario"]

    # Verifica quais colunas obrigatórias estão faltando
    colunas_faltantes = [col for col in colunas_obrigatórias if col not in df.columns]

    # Se houver colunas faltantes, levanta um erro
    if colunas_faltantes: 
        raise ValueError(f"Colunas obrigatórias ausentes: {colunas_faltantes}")
    
    # Converte a coluna data_venda para formato de data e depois para string no formato YYYY-MM-DD
    df["data_venda"] = pd.to_datetime(df["data_venda"], errors="coerce", dayfirst=True).dt.strftime("%Y-%m-%d")

    # Converte a coluna quantidade para valores numéricos
    df["quantidade"] = pd.to_numeric(df["quantidade"], errors="coerce")

    # Remove a indicação de moeda (R$) e converte vírgula em ponto para depois converter para número
    df["preco_unitario"] = (
        df["preco_unitario"]
        .astype(str)
        .str.replace("R$", "")
        .str.replace(",", ".")
        .str.strip()
    )

    # Converte a coluna preco_unitario para valores numéricos
    df["preco_unitario"] = pd.to_numeric(df["preco_unitario"], errors="coerce")

    # Remove linhas com valores ausentes (NaN)
    df = df.dropna()
    # Cria uma nova coluna calculando a receita (quantidade * preço)
    df["receita"] = df["quantidade"] * df["preco_unitario"]

    # Remove linhas duplicadas
    df = df.drop_duplicates()

    # Cria os diretórios de saída se não existirem
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    # Salva o DataFrame limpo em um arquivo CSV com separador ponto-e-vírgula
    df.to_csv(OUTPUT_FILE, index=False, sep=";", encoding="utf-8-sig")

    # Imprime mensagens de conclusão e informações sobre o processamento
    print("Processo de ETL concluído com sucesso!")
    print(f"Arquivo limpo salvo em: {OUTPUT_FILE}")
    print(f"Total de registros processados: {len(df)}")

# Verifica se o script está sendo executado diretamente e chama a função main
if __name__ == "__main__":
    main()