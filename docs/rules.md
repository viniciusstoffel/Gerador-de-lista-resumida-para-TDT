# Regras de Negócio - TDT Generator

## Sinais

### Tipos
- **A**: Analógico (medições, grandezas contínuas)
- **C**: Comando (controle, atuação remota)
- **D**: Discreto (sinais binários, alarmes, status)

### Unicidade
- A sigla sozinha NÃO é única
- Chave composta: MÓDULO + SIGLA
- Um mesmo sinal pode aparecer em módulos diferentes

### Caso Especial: Discreto + Comando
- Quando um sinal discreto possui comando associado:
  - Mesma sigla, tipos diferentes (D e C)
  - O sistema detecta o par automaticamente
  - Discreto = leitura (Read)
  - Comando = escrita (Write)

## Validação

### Inclusão
- Apenas sinais com coluna "Utilizado?" = "SIM" são processados
- Sinais marcados como "NÃO" são ignorados

### Matching
- Matching exato de sigla (case-insensitive)
- Tabela DE->PARA para siglas renomeadas
- Sem fuzzy matching nesta versão

### Erros
- Todos os erros são registrados
- O pipeline NUNCA interrompe no primeiro erro
- Processamento completo de todos os sinais

## Output

### Formato Analógico
| SIGLA SINAL | NOME | Escala | INDEX DNP3 | AOR |
|------------|------|--------|------------|-----|

### Formato Discreto
| SIGLA SINAL | NOME | INDEX DNP3 - Entrada | INDEX DNP3 - Comando | AOR |
|------------|------|---------------------|---------------------|-----|

### Aba de Erros
| Aba | Linha | SIGLA SINAL | Módulo | Tipo | Motivo |
|-----|-------|-------------|--------|------|--------|

## Configuração

- Último diretório de input/output é persistido
- Última base ADMS usada é persistida
- Configurações em JSON em app/config/settings.json
