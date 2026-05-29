# Workflow do Pipeline TDT

## Fluxo Completo

```
[Input Excel] → [Parser] → [Preprocessor] → [Validator]
                                                     ↓
                                              [Matcher] ← [Base ADMS]
                                                     ↓
                                              [Exporter] → [Output Excel]
                                                     ↓
                                              [Logs + Erros]
```

## Etapas

### 1. Leitura do Input (ExcelReader)
- Abre arquivo Excel com openpyxl (data_only=True para resolver fórmulas)
- Identifica todas as abas disponíveis

### 2. Parsing (Parser)
- Detecta linhas de cabeçalho dinamicamente em qualquer aba
- Mínimo de 5 campos correspondentes ao cabeçalho padrão
- Suporta múltiplos blocos de cabeçalho na mesma aba
- Extrai: Utilizado?, Subestação, Módulo, Equipamento, Tipo, Descrição, Sigla, Nome

### 3. Pré-processamento (Preprocessor)
- Uppercase em siglas e módulos
- Trim de espaços
- Remoção de espaços extras

### 4. Filtragem (SignalRules)
- Mantém apenas sinais com Utilizado = "SIM"

### 5. Validação (Validator)
- Verifica se a sigla existe na base ADMS
- Verifica se o tipo (A/C/D) é válido
- Gera ValidationResult para cada sinal

### 6. Matching (Matcher)
- Matching exato de sigla contra base ADMS
- Matching via tabela DE->PARA
- Detecção de pares Discreto + Comando (mesma sigla)

### 7. Exportação (Exporter)
- Aba "Analogicos": SIGLA SINAL, NOME, Escala, INDEX DNP3, AOR
- Aba "Discreto": SIGLA SINAL, NOME, INDEX DNP3 - Entrada, INDEX DNP3 - Comando, AOR
- Aba "Erros": Aba, Linha, SIGLA SINAL, Módulo, Tipo, Motivo

### 8. Logs
- Arquivo timestamp em data/logs/
- Console em tempo real na interface
- Estatísticas: encontrados, não encontrados, tempo de execução
