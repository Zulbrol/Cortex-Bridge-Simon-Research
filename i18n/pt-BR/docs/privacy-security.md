[English / original](../../../docs/privacy-security.md) · [Português (Brasil)](../README.md)

# Privacidade e segurança

Ameaças incluem dispositivos LAN não confiáveis, provedores comprometidos, documentos maliciosos, roteamento não pretendido, credenciais roubadas, repetição de requisições e comprometimento do host. A orientação zero trust do NIST [4](references.md) não concede confiança apenas pela localização na rede.

| Área | Controles e validação propostos |
|---|---|
| Identidade | Clientes autenticados, privilégio mínimo, credenciais revogáveis e isolamento |
| Transporte | Criptografia autenticada para LAN; endpoints administrativos privados |
| Roteamento | Política somente local que bloqueia em caso de falha; destino remoto e consentimento explícitos |
| Ferramentas | Limites de workspace e privilégios separados; confirmação de operações sensíveis |
| Armazenamento | Controles de retenção/exclusão, segredos e backups protegidos |
| Memória | Adesão explícita; sem memória não selecionada nem captura oculta de conversas |
| Recuperação | Timeouts limitados, nova tentativa explícita, sem repetição automática de efeitos incertos |
| Auditoria | Registros de rota e resultado sem conteúdo pessoal nem segredos |

Verificações de bancada registradas não são certificação de segurança nem teste de intrusão. O shell histórico do Cortex não é um sandbox de SO. O desenho LAN final permanece proposto. Não publique detalhes exploráveis, credenciais ou registros pessoais em issues públicas.
