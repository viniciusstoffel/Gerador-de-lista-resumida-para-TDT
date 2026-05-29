# TDT Generator

Sistema desktop para geração de listas resumidas TDT a partir de planilhas Excel de entrada e base padrão ADMS.

## Instalação

### Requisitos
- Python 3.12+
- Windows 10/11

### Dependências
```bash
pip install -r requirements.txt
```

## Execução

```bash
python app/main.py
```

Ou via script:
```bash
run.bat
```

## Uso

1. Abra a aplicação
2. Selecione o **arquivo de input** (Excel com sinais)
3. Selecione a **base ADMS** (Excel com padrões)
4. Selecione a **pasta de output**
5. Clique em **PROCESSAR**
6. Corrija erros manualmente no input e reprocesse até zerar

## Estrutura do Projeto

```
project_root/
├── app/          # Código fonte
│   ├── main.py   # Entry point
│   ├── gui/      # Interface gráfica
│   ├── core/     # Pipeline de processamento
│   ├── models/   # Modelos de dados
│   ├── services/ # Serviços auxiliares
│   ├── rules/    # Regras de negócio
│   ├── config/   # Configurações
│   └── utils/    # Utilitários
├── data/         # Dados (inputs, outputs, logs)
├── docs/         # Documentação
├── tests/        # Testes unitários
└── requirements.txt
```

## Funcionamento

1. Lê Excel de input com detecção dinâmica de cabeçalhos
2. Normaliza e filtra sinais (apenas Utilizado=SIM)
3. Valida contra base ADMS
4. Gera output com abas: Analogicos, Discreto, Erros
5. Logs completos em data/logs/

## Empacotamento

```bash
pyinstaller --onefile --windowed --name "TDTGenerator" app/main.py
```

## Licença

Uso interno.
