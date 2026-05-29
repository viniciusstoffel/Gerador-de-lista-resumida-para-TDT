# Melhorias Futuras

## Curto Prazo

### Fuzzy Matching
- Implementar correspondência aproximada de siglas
- Sugestões automáticas para siglas não encontradas
- Algoritmo Levenshtein ou similar

### Autocorreção
- Baseado em erros históricos
- Aprendizado com correções manuais do usuário
- Cache de correções anteriores

### Processamento Batch
- Múltiplos arquivos de input simultaneamente
- Pastas monitoradas (watch folder)
- Relatório consolidado

## Médio Prazo

### Múltiplos Templates
- Suporte a diferentes formatos de input
- Templates configuráveis pelo usuário
- Mapeamento visual de colunas

### Estatísticas e Relatórios
- Dashboard com métricas de processamento
- Histórico de sessões
- Gráficos de erros por tipo/módulo

### Regras Avançadas
- Validação cruzada entre sinais
- Regras de consistência (ex: não pode ter comando sem discreto)
- Perfis de validação por tipo de equipamento

## Longo Prazo

### Cache Inteligente
- Cache de base ADMS para carregamento rápido
- Cache de resultados de matching
- Cache de mapeamentos DE->PARA

### Suporte a IA
- Classificação automática de novos sinais
- Sugestão de mapeamento baseada em similaridade semântica
- Detecção de anomalias

### API REST
- Disponibilizar pipeline como serviço
- Integração com outros sistemas
- Processamento remoto

### Interface Web
- Alternativa à interface desktop
- Acesso remoto
- Colaboração entre equipes
