# ETL com Pandas e Docker

Projeto simples de Engenharia de Dados que executa um processo ETL usando Python, Pandas e Docker.

O objetivo é ler um arquivo CSV bruto, aplicar tratamentos nos dados e gerar um novo CSV final tratado.

## Fluxo do Projeto

```text
CSV bruto -> tratamento com Pandas -> CSV tratado
```

## Estrutura do Projeto

```
etl-pandas-docker/
├── app/
│   └── etl.py
├── data/
│   ├── input/
│   │   └── vendas.csv
│   └── output/
│       └── vendas_tratadas.csv
├── Dockerfile
├── requirements.txt
└── README.md
```
## Regras de Transformação

O processo ETL realiza as seguintes etapas:

1. Lê o arquivo `data/input/vendas.csv`
2. Padroniza os nomes das colunas
3. Corrige nomes de colunas importantes
4. Padroniza datas
5. Converte quantidade para número
6. Converte preço unitário para número
7. Remove registros nulos
8. Calcula a coluna receita
9. Remove registros duplicados
10. Salva o resultado em `data/output/vendas_tratadas.csv`
## Como Executar Localmente

Instale as dependências:

```powershell
python -m pip install -r requirements.txt
```

Execute o ETL:

```powershell
python app\etl.py
```
## Como Executar Com Docker

Construa a imagem:

```powershell
docker build -t etl-pandas .
```

Execute o container usando volume:

```powershell
docker run -v ${PWD}/data:/app/data etl-pandas
```
## Saída Esperada

Após executar o processo, o arquivo tratado será criado em:

```
data/output/vendas_tratadas.csv
```
## Tecnologias Utilizadas

- Python
- Pandas
- Docker
## Conceitos Praticados

- Organização de projeto de dados
- Separação entre código e dados
- Leitura e escrita de CSV
- Tratamento de dados com Pandas
- Criação de job batch
- Criação de imagem Docker
- Execução de container com volume