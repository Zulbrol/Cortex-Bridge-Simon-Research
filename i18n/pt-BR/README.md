[English](../../README.md) · [Português (Brasil)](../pt-BR/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [简体中文](../zh-Hans/README.md) · [हिन्दी](../hi/README.md) · [العربية](../ar/README.md) · [Bahasa Indonesia](../id/README.md) · [বাংলা](../bn/README.md) · [اردو](../ur/README.md) · [Todos os idiomas](../README.md)

<p align="center"><img src="../../media/branding/research-banner.svg" alt="Cortex Bridge Simon — pesquisa em IA com prioridade à execução local" width="100%"></p>

# Cortex · Bridge · Simon
**Infraestrutura de IA com prioridade à execução local para residências e pequenas empresas.**  
Pesquisa tecnológica independente · Brasil · dezembro de 2026

[Portfólio técnico (PDF em português)](../../presentation/Research-Portfolio-v0.3.pt-BR.pdf) · [PDF original em inglês](../../presentation/Research-Portfolio-v0.3.pdf) · [Evidências](docs/evidence.md) · [Demonstração](media/README.md) · [Cronograma](docs/roadmap.md)

> Protótipo em fase de pesquisa. Há testes de bancada e medições históricas de software. O equipamento dedicado, a operação segura em rede local (LAN), a validação de ponta a ponta com modelos reais e os benefícios ambientais ainda não foram verificados.

**Checkpoint de desenvolvimento de 12/12:** [relato do Windows R05 e da integração local](docs/checkpoint-2026-12-12.md). Registros comprobatórios pendentes; sem aceite final ou nova reprodução independente.

## O ecossistema

Um equipamento compacto sob controle do usuário poderia executar tarefas de IA compatíveis no próprio equipamento e atender dispositivos autorizados. O uso opcional de serviços remotos dependeria de escolha explícita. Investigamos acesso, privacidade e desempenho ambiental com qualidade comparável nas tarefas.

| Componente | Papel | Evidência |
|---|---|---|
| Simon | Assistente, conversação, agenda e controles de tarefas | [Interface candidata e verificações de bancada](media/README.md) |
| Bridge | Serviço local autenticado e roteamento de clientes | [Testes do piloto](evidence/bridge/pytest-excerpt.md) e [registro de recuperação](../../evidence/bridge/recovery.log) |
| Cortex | Fluxos de agentes, roteamento e Gateway | [Teste MCP](../../evidence/cortex/mcp-retest.log) e [entrega de arquivos](../../evidence/cortex/text-png.log) |
| Equipamento | Computador compacto disponível no mercado | [Pesquisa proposta](docs/roadmap.md); não construído |

## Demonstração

[![Central do Simon](../../media/screenshots/Simon-01-Central.png)](media/README.md)

*Versão candidata do Simon, Linux/Chromium, 10 de dezembro de 2026. Conexões indisponíveis e não verificadas estão visíveis. A captura não valida o executável para Windows.*

[**Assistir/baixar o vídeo original de 16,32 segundos**](../../media/demonstrations/Simon-interface-em-uso.mp4) · [Conversa](../../media/screenshots/Simon-02-Conversa.png) · [Painel rápido](../../media/screenshots/Simon-03-Painel.png)

O vídeo usa respostas de teste controladas. Não comprova geração por um modelo real nem reprodução em alto-falante.

## Resultados registrados

- Simon: 33 verificações de renderização (11 telas ou painéis × três larguras); seis execuções de testes de regressão aprovadas.
- Cortex: sete ferramentas MCP testadas com um Gateway local real, sem executar inferência naquele reteste.
- Bridge: dez testes do piloto aprovados; recuperação registrada de HTTP 503 sem reexecução automática.
- Integração: quatro grupos de testes aprovados para identidade dos clientes, solicitações sobrepostas, nova tentativa explícita e separação na interface, com respostas controladas.

[Registros selecionados e proveniência](evidence/README.md) · [Registro completo de evidências](docs/evidence.md). Os testes não foram reexecutados durante esta revisão documental.

## Questões de pesquisa

**Acesso:** é possível reduzir o custo total mantendo qualidade comparável? **Privacidade:** tarefas compatíveis que lidam com dados sensíveis podem permanecer no equipamento, com autorização explícita para mudar a rota? **Meio ambiente:** em que condições os impactos de eletricidade e água por tarefa concluída são menores? Essas são perguntas de pesquisa; não há economia comprovada.

## Documentação

| Documento | Finalidade |
|---|---|
| [Arquitetura](docs/architecture.md) | Topologia histórica, de bancada e proposta |
| [Status](docs/status.md) · [Validação](docs/validation-plan.md) | Matriz de capacidades e protocolo de aceitação |
| [Segurança](docs/privacy-security.md) · [Sustentabilidade](docs/sustainability.md) | Modelo de ameaças e metodologia de medição |
| [Cronograma](docs/roadmap.md) · [Orçamento](docs/budget.md) | Plano de pesquisa de seis meses e custos indicativos |
| [Trabalhos relacionados](docs/related-work.md) · [Riscos](docs/risks.md) | Posicionamento e limitações |
| [Atribuição](docs/attribution.md) · [Referências](docs/references.md) | Bases de terceiros e fontes externas |
| [Portfólio](presentation/README.md) · [Histórico](CHANGELOG.md) | Versão histórica em PDF e histórico da documentação |

## Proveniência

Repositório mantido pela conta Zulbrol. O desenvolvedor estima ter trabalhado cerca de seis meses, dez horas por semana, com assistência de IA. Softwares e modelos existentes mantêm suas respectivas licenças. Este repositório contém documentação pública e evidências selecionadas, não código-fonte privado, credenciais ou o arquivo completo de evidências.

Este portfólio técnico assistido por IA não é uma proposta de financiamento escrita pelo candidato. Confirme as regras da instituição antes de enviar ou incluir links para material de apoio.
