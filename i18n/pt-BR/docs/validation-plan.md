[Original em inglês](../../../docs/validation-plan.md) · [Português (Brasil)](../README.md)

# Protocolo de validação do protótipo

Este protocolo propõe critérios de aceitação; não relata a execução de testes. Fixe versões, hashes dos pacotes, sistema operacional, hardware, modelo e ambiente de execução, dados de teste, comandos e resultados esperados. Use perfis descartáveis e entradas sintéticas. Registre falhas e testes ignorados e mantenha uma forma de voltar à versão anterior.

| ID | Experimento | Meta inicial de aceitação |
|---|---|---|
| A1 | Inicialização/reinicialização nativa | Versão exata confirmada; retorno à versão anterior testado |
| A2 | Inferência local real | Pelo menos dez solicitações fixas; respostas geradas pelo modelo real; zero requisições externas não autorizadas |
| A3 | Isolamento de clientes e recuperação | Nenhum conteúdo entre sessões nem repetição automática de solicitações incertas |
| A4 | Áudio/HUD | Dez ensaios repetidos com microfone/alto-falante físicos; registrar distorção por saturação, interrupção da fala, latência e escala da interface |
| A5 | Memória persistente | Criar, consultar, editar e excluir memórias com habilitação explícita; verificar reinício, isolamento e que memórias não selecionadas não sigam na requisição |
| A6 | Obsidian | Cofre descartável: verificar notas, vínculos, edições e exclusões reais; documentar em que direção ocorre a sincronização |
| A7 | Rotas remotas | Elegibilidade e autorização de custo explícitas; sem fallback pago silencioso |
| A8 | Bridge V1 | Mapear todos os requisitos aplicáveis a evidências de versão congelada |

## Equipamento

Selecione um computador após verificar a compatibilidade do ambiente de execução, sistema, RAM e drivers, além do preço. Teste pelo menos dois clientes autorizados simultâneos na rede local, transporte criptografado autenticado, rejeição de cliente desconhecido/revogado e interrupção de serviço. A API administrativa deve permanecer restrita.

## Experimentos comparativos

Use pelo menos 20 tarefas distintas e três repetições por condição quando viável. Compare critérios de correção equivalentes, não apenas contagens iguais de tokens. Registre resultados, contexto, latência, inicialização com modelo frio ou já carregado, tokens, consumo ocioso, Wh medidos na tomada por tarefa bem-sucedida e tentativas falhas. Acompanhe custo incluindo amortização e eletricidade. Não invente valores indisponíveis de energia/água da nuvem.

Cada entrada de evidência deve incluir data, versão, ambiente, procedimento, resultados esperados e observados, tempo decorrido, hash do arquivo de origem e limitações. Só uma nova execução do procedimento permite chamar o resultado de reprodução independente.
