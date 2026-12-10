[English / original](../../../docs/validation-plan.md) · [Português (Brasil)](../README.md)

# Protocolo de validação do protótipo

Metas propostas de aceitação de engenharia; nenhuma nova execução é alegada. Congele versões, hashes de pacotes, SO, hardware, modelo/runtime, dados de teste, comandos e resultados esperados. Use perfis descartáveis e entradas sintéticas. Preserve falhas/testes ignorados e rollback.

| ID | Experimento | Meta inicial de aceitação |
|---|---|---|
| A1 | Inicialização/reinicialização nativa | Versão exata e rollback confirmados |
| A2 | Inferência local real | Pelo menos dez solicitações fixas; saídas reais de modelo; zero requisições externas não autorizadas |
| A3 | Isolamento de clientes e recuperação | Nenhum conteúdo entre sessões nem repetição automática de solicitações incertas |
| A4 | Áudio/HUD | Dez ensaios repetidos com microfone/alto-falante físicos; registrar clipping, interrupção, latência e escala |
| A5 | Memória persistente | CRUD com adesão explícita, reinício, isolamento, sem memória não selecionada no payload |
| A6 | Obsidian | Vault descartável: registros/links reais, edições e exclusão; documentar direção da sincronização |
| A7 | Rotas remotas | Elegibilidade e autorização de custo explícitas; sem fallback pago silencioso |
| A8 | Bridge V1 | Mapear todos os requisitos aplicáveis a evidências de versão congelada |

## Equipamento

Selecione host compatível após verificar runtime, SO, RAM, drivers e preço. Teste pelo menos dois clientes LAN autorizados simultâneos, transporte criptografado autenticado, rejeição de cliente desconhecido/revogado e interrupção de serviço. Sem exposição descontrolada da API administrativa.

## Experimentos comparativos

Use pelo menos 20 tarefas distintas e três repetições por condição quando viável. Compare critérios de correção equivalentes, não apenas contagens iguais de tokens. Registre resultados, contexto, latência, inicialização fria/quente, tokens, consumo ocioso, Wh medidos na tomada por tarefa bem-sucedida e tentativas falhas. Acompanhe custo incluindo amortização e eletricidade. Não invente valores indisponíveis de energia/água da nuvem.

Cada entrada de evidência deve incluir data, versão, ambiente, procedimento, resultados esperados e observados, tempo decorrido, hash de origem e limitações. Reprodução independente exige nova execução real.
