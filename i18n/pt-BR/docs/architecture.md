[English / original](../../../docs/architecture.md) · [Português (Brasil)](../README.md)

# Arquitetura e limites dos dados

## Referência histórica

```mermaid
flowchart LR
    S[Simon histórico] -. Alternativa local de texto .-> G[Cortex Gateway]
    S -. Voz remota .-> R[Provedor de nuvem]
    C[Cortex desktop] --> G
    B[Piloto Bridge em loopback] --> G
    G --> L[Runtime local]
    G -. Rota configurada .-> R
```

Este é o desenho documentado anteriormente, não uma evidência da versão integrada mais recente.

## Bancada de dezembro

```mermaid
flowchart LR
    S[Simon candidato / Chromium] --> B[Listener Bridge]
    B --> G[Gateway local]
    C[Cliente de teste Cortex] --> G
    M[Ferramentas MCP] --> G
    G --> T[Inferência controlada de teste]
    S -. Bancada separada .-> P[Piper PCM / destino de teste]
```

Os testes registrados de isolamento de clientes, recuperação e ferramentas ocorreram em versões candidatas de bancada, não necessariamente na mesma revisão. O reteste MCP não envolveu inferência. A síntese de fala local foi testada separadamente. Veja [evidências](evidence.md).

## Equipamento proposto

```mermaid
flowchart LR
    D[Clientes LAN autorizados] --> A[Acesso autenticado]
    subgraph Host[Host compacto proposto]
    A --> S[Simon]
    S --> B[Bridge]
    B --> C[Cortex e Gateway]
    C --> L[Inferência local]
    C --> M[Armazenamento local]
    end
    C -. Solicitações remotas explicitamente aprovadas .-> R[Serviços de nuvem opcionais]
```

O dispositivo não precisa substituir o roteador. Sistema operacional, hardware e protocolo de acesso ainda serão selecionados. Mantenha endpoints administrativos privados; uma rede local não é um limite confiável por si só.

| Dados | Política pretendida | Validação |
|---|---|---|
| Prompts e anexos | Locais quando selecionado; sem fallback remoto silencioso | Bancada controlada; teste de saída de dados com modelo real pendente |
| Memória | Seleção explícita, persistência local, exclusão | Bancada 05D; Obsidian pendente |
| Credenciais | Armazenamento local protegido; nunca nos logs | Tokens sintéticos; revisão final pendente |
| Resultados de tarefas | Isolamento de sessão e nova tentativa explícita | Bancada aprovada; integração nativa pendente |
| Chamadas externas | Autorização explícita de destino e custo | Integração com provedores pendente |

Veja [segurança](privacy-security.md) e [validação](validation-plan.md).
