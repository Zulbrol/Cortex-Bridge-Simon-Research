[Original em inglês](../../../docs/privacy-security.md) · [Português (Brasil)](../README.md)

# Privacidade e segurança

Ameaças incluem dispositivos não confiáveis na rede local, provedores comprometidos, documentos maliciosos, envio pela rota errada, credenciais roubadas, repetição de requisições e comprometimento do host. A arquitetura de confiança zero descrita pelo [NIST SP 800-207](references.md) não presume que um dispositivo seja confiável só por estar em determinada rede.

| Área | Controles e validação propostos |
|---|---|
| Identidade | Clientes autenticados, privilégio mínimo, credenciais revogáveis e isolamento |
| Transporte | Criptografia autenticada para LAN; interfaces administrativas restritas |
| Roteamento | Política somente local que bloqueia em caso de falha; destino remoto e consentimento explícitos |
| Ferramentas | Limites do ambiente de trabalho e permissões separadas; confirmação de operações sensíveis |
| Armazenamento | Controles de retenção/exclusão, segredos e backups protegidos |
| Memória | Adesão explícita; sem memória não selecionada nem captura oculta de conversas |
| Recuperação | Prazos máximos de espera, nova tentativa explícita, sem repetição automática de efeitos incertos |
| Auditoria | Registros de rota e resultado sem conteúdo pessoal nem segredos |

Os testes de bancada documentados não equivalem a uma certificação de segurança nem a um teste de intrusão. O terminal de uma versão anterior do Cortex não constitui um ambiente isolado pelo sistema operacional. A arquitetura final para a rede local ainda é uma proposta. Não publique detalhes exploráveis, credenciais ou registros pessoais em issues públicas.
