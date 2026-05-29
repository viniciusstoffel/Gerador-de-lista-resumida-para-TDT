# Arquitetura do Sistema TDT Generator

## Visão Geral

Sistema desktop em Python para geração de listas resumidas TDT a partir de planilhas Excel de entrada e base padrão ADMS.

## Módulos

### `app/main.py`
Ponto de entrada da aplicação. Inicializa a interface gráfica.

### `app/gui/`
Interface gráfica construída com Tkinter + ttkbootstrap.

- `main_window.py`: Janela principal com todos os componentes
- `components/file_selector.py`: Seletor de arquivos/pastas
- `components/console_panel.py`: Painel de console com log em tempo real
- `components/progress_bar.py`: Barra de progresso
- `components/buttons.py`: Botões de ação
- `styles/theme.py`: Temas disponíveis

### `app/core/`
Módulo central de processamento (pipeline).

- `pipeline.py`: Orquestrador do pipeline completo
- `preprocessor.py`: Normalização de texto (uppercase, trim)
- `parser.py`: Parsing dinâmico de planilhas Excel
- `validator.py`: Validação contra base ADMS
- `matcher.py`: Matching de siglas (exato + DE->PARA)
- `exporter.py`: Exportação para Excel output
- `error_handler.py`: Gerenciamento de erros
- `logger.py`: Logging centralizado

### `app/models/`
Modelos de dados.

- `signal.py`: Representação de um sinal
- `validation_result.py`: Resultado de validação
- `output_row.py`: Linhas de output (analógico/discreto)
- `config.py`: Configuração da aplicação

### `app/services/`
Serviços auxiliares.

- `excel_reader.py`: Leitura de arquivos Excel
- `excel_writer.py`: Escrita de arquivos Excel
- `config_service.py`: Persistência de configurações
- `log_service.py`: Serviço de logging

### `app/rules/`
Regras de negócio.

- `signal_rules.py`: Regras gerais de sinais
- `analog_rules.py`: Regras para sinais analógicos
- `discrete_rules.py`: Regras para sinais discretos
- `command_rules.py`: Regras para sinais de comando

### `app/utils/`
Utilitários.

- `constants.py`: Constantes do sistema
- `text_utils.py`: Manipulação de texto
- `excel_utils.py`: Utilitários Excel
- `path_utils.py`: Utilitários de path

## Princípios

- **Modularidade**: Cada módulo tem responsabilidade única
- **Separação**: Core, GUI, Services, Rules são independentes
- **Extensibilidade**: Novos validadores, regras e formatos podem ser adicionados
- **Rastreabilidade**: Logs completos em arquivo e console
