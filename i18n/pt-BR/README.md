[English](../../README.md) · [Português (Brasil)](../pt-BR/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [简体中文](../zh-Hans/README.md) · [हिन्दी](../hi/README.md) · [العربية](../ar/README.md) · [Bahasa Indonesia](../id/README.md) · [বাংলা](../bn/README.md) · [اردو](../ur/README.md) · [All languages](../README.md)

<p align="center"><img src="../../media/branding/research-banner.svg" alt="Cortex Bridge Simon — pesquisa em IA com prioridade à execução local" width="100%"></p>

# Cortex · Bridge · Simon
**Infraestrutura de IA com prioridade à execução local para residências e pequenas empresas.**  
Pesquisa tecnológica independente · Brasil · dezembro de 2026

[Portfólio técnico (PDF em inglês)](../../presentation/Research-Portfolio-v0.3.pdf) · [Evidências](docs/evidence.md) · [Demonstração](media/README.md) · [Cronograma](docs/roadmap.md)

> Protótipo em fase de pesquisa. Há testes de bancada e medições históricas de software. O equipamento dedicado, a LAN segura, a aceitação ponta a ponta com modelos reais e os benefícios ambientais ainda não foram verificados.

## O ecossistema

Um equipamento compacto sob controle do usuário poderia executar cargas de IA compatíveis localmente e atender dispositivos autorizados. Rotas remotas opcionais seriam selecionadas explicitamente. Investigamos acesso, privacidade e desempenho ambiental com qualidade comparável nas tarefas.

| Componente | Papel | Evidência |
|---|---|---|
| Simon | Assistente, conversação, agenda e controles de tarefas | [Interface candidata e verificações de bancada](media/README.md) |
| Bridge | Serviço local autenticado e roteamento de clientes | [Piloto e registros de recuperação](evidence/README.md) |
| Cortex | Fluxos de agentes, roteamento e Gateway | [MCP e entrega de arquivos](evidence/README.md) |
| Equipamento | Host comercial compacto | [Pesquisa proposta](docs/roadmap.md); não construído |

## Demonstração

[![Central do Simon](../../media/screenshots/Simon-01-Central.png)](media/README.md)

*Versão candidata do Simon, Linux/Chromium, 10 de dezembro de 2026. Conexões indisponíveis e não verificadas estão visíveis. Não é um resultado de aceitação do executável Windows.*

[**Assistir/baixar o vídeo original de 16,32 segundos**](../../media/demonstrations/Simon-interface-em-uso.mp4) · [Conversa](../../media/screenshots/Simon-02-Conversa.png) · [Painel rápido](../../media/screenshots/Simon-03-Painel.png)

O vídeo utiliza respostas controladas de modelos. Não comprova inferência ao vivo nem reprodução física de áudio.

## Resultados registrados

- Simon: 33 casos de renderização (11 superfícies × três larguras); seis execuções de regressão aprovadas.
- Cortex: sete ferramentas MCP exercitadas contra um Gateway local real; zero inferência nesse reteste.
- Bridge: dez testes do piloto aprovados; recuperação registrada de HTTP 503 sem reexecução automática.
- Integração: quatro grupos PASS registrados para identidade, solicitações simultâneas, nova tentativa e separação da interface, com saídas controladas.

[Registros selecionados e proveniência](evidence/README.md) · [Registro completo de evidências](docs/evidence.md). Os testes não foram reexecutados durante esta revisão documental.

## Questões de pesquisa

**Acesso:** menor custo total com qualidade comparável? **Privacidade:** fluxos sensíveis compatíveis permanecem locais, com autorização explícita de roteamento? **Meio ambiente:** em quais condições os impactos associados à eletricidade e à água são menores por tarefa bem-sucedida? São hipóteses de pesquisa, não economias verificadas.

## Documentação

| Documento | Finalidade |
|---|---|
| [Arquitetura](docs/architecture.md) | Topologia histórica, de bancada e proposta |
| [Status](docs/status.md) · [Validação](docs/validation-plan.md) | Matriz de capacidades e protocolo de aceitação |
| [Segurança](docs/privacy-security.md) · [Sustentabilidade](docs/sustainability.md) | Modelo de ameaças e metodologia de medição |
| [Cronograma](docs/roadmap.md) · [Orçamento](docs/budget.md) | Plano de pesquisa de seis meses e custos indicativos |
| [Trabalhos relacionados](docs/related-work.md) · [Riscos](docs/risks.md) | Posicionamento e limitações |
| [Atribuição](docs/attribution.md) · [Referências](docs/references.md) | Bases de terceiros e fontes externas |
| [Portfólio](presentation/README.md) · [Histórico](CHANGELOG.md) | PDF congelado e histórico documental |

## Proveniência

Mantido sob Zulbrol. Desenvolvimento individual assistido por IA; aproximadamente seis meses e dez horas por semana são estimativas relatadas pelo desenvolvedor. Softwares e modelos existentes mantêm suas respectivas licenças. Este repositório contém documentação pública e evidências selecionadas, não código-fonte privado, credenciais ou o arquivo completo de evidências.

Este portfólio técnico assistido por IA não é uma proposta de financiamento escrita pelo candidato. Confirme as regras da instituição antes de enviar ou vincular material de apoio.
