[Original em inglês](../../../docs/architecture.md) · [Português (Brasil)](../README.md)

# Arquitetura e limites dos dados

## Referência histórica

```mermaid
flowchart LR
    S[Simon histórico] -. Rota alternativa de texto local .-> G[Cortex Gateway]
    S -. Voz remota .-> R[Provedor de nuvem]
    C[Cortex para desktop] --> G
    B[Piloto do Bridge no próprio computador] --> G
    G --> L[Ambiente de execução local]
    G -. Rota configurada .-> R
```

Este diagrama representa a arquitetura documentada à época. Não comprova a integração da versão mais recente.

## Bancada de dezembro

```mermaid
flowchart LR
    S[Simon candidato / Chromium] --> B[Serviço Bridge]
    B --> G[Gateway local]
    C[Cliente de teste Cortex] --> G
    M[Ferramentas MCP] --> G
    G --> T[Inferência controlada de teste]
    S -. Bancada separada .-> P[Piper PCM / destino de teste]
```

Os testes registrados de isolamento de clientes, recuperação e ferramentas ocorreram em versões candidatas de bancada, não necessariamente na mesma revisão. No teste do MCP, não houve geração de respostas pelo modelo. A síntese de fala local foi testada separadamente. Veja [evidências](evidence.md).

## Equipamento proposto

```mermaid
flowchart LR
    D[Clientes autorizados na rede local] --> A[Acesso autenticado]
    subgraph Host[Computador compacto proposto]
    A --> S[Simon]
    S --> B[Bridge]
    B --> C[Cortex e Gateway]
    C --> L[Inferência local]
    C --> M[Armazenamento local]
    end
    C -. Solicitações remotas explicitamente aprovadas .-> R[Serviços de nuvem opcionais]
```

O dispositivo não precisa substituir o roteador. Sistema operacional, hardware e protocolo de acesso ainda serão selecionados. As interfaces administrativas devem permanecer privadas. Estar na rede local não torna um cliente confiável.

| Dados | Política pretendida | Validação |
|---|---|---|
| Instruções e anexos | Permanecem locais quando o modo local está ativo; sem troca silenciosa para serviços remotos | Testes com respostas controladas; teste de tráfego externo com modelo real pendente |
| Memória | Seleção explícita, persistência local, exclusão | Bancada 05D; Obsidian pendente |
| Credenciais | Armazenamento local protegido; nunca nos logs | Tokens sintéticos; revisão final pendente |
| Resultados de tarefas | Isolamento de sessão e nova tentativa explícita | Bancada aprovada; integração nativa pendente |
| Chamadas externas | Autorização explícita de destino e custo | Integração com provedores pendente |

Veja [segurança](privacy-security.md) e [validação](validation-plan.md).

## 12 de dezembro — topologia local instalada relatada

O [checkpoint do handoff](checkpoint-2026-12-12.md) descreve Simon e Cortex compartilhando um processo Bridge local e um slot Qwen. O Cortex possui também integração MCP via stdio, somente leitura, com três operações no Goose nativo. O perfil relatado desativa rotas externas e distingue credencial, verificação e ativação explícita. A fila limita metadados à identidade; grafo de memória e mapa de rota observada são superfícies distintas. Trata-se de topologia relatada, não auditoria de tráfego verificada nem arquitetura final do equipamento. Limites em CP12-02–06.
