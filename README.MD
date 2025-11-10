# PipeFlowSimple

Projeto de exemplo de pipeline simples em Python para processamento de arquivos CSV de forma local.

## Estrutura do projeto

```
PipeFlowSimple/
├─ input/               # Coloque arquivos CSV aqui (ex: input.csv)
├─ output/              # Arquivos processados serão salvos aqui
├─ pipeline.py          # Script principal da pipeline
└─ README.md            # Este arquivo com instruções
```

## Descrição do pipeline

* Lê todos os arquivos `.csv` da pasta `input/`
* Aplica uma transformação em cada linha (ex.: converte todo o texto para maiúsculas)
* Salva os arquivos processados na pasta `output/` com prefixo `processed_`
* Cria automaticamente as pastas `input` e `output` caso não existam

## Como executar

1. Abra o terminal na pasta raiz do projeto `PipeFlowSimple/`
2. Certifique-se de que há pelo menos um arquivo CSV em `input/`
3. Execute o script:

```bash
python pipeline.py
```

4. Verifique os arquivos processados em `output/`

## Exemplo de arquivo CSV de entrada

`input/input.csv`:

```
nome,idade,cidade
Ana,25,São Paulo
Bruno,30,Rio de Janeiro
Carla,28,Belo Horizonte
Diego,35,Curitiba
Elisa,22,Porto Alegre
```

## Resultado esperado

`output/processed_input.csv`:

```
NOME,IDADE,CIDADE
ANA,25,SÃO PAULO
BRUNO,30,RIO DE JANEIRO
CARLA,28,BELO HORIZONTE
DIEGO,35,CURITIBA
ELISA,22,PORTO ALEGRE
```

## Observações

* O script pode processar múltiplos arquivos CSV na pasta `input/`
* Todas as linhas serão transformadas em maiúsculas (incluindo cabeçalho)
* É possível evoluir o pipeline para não alterar o cabeçalho e aplicar outras transformações
