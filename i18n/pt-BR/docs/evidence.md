[English / original](../../../docs/evidence.md) · [Português (Brasil)](../README.md)

# Registro de evidências técnicas

Status: revisão documental preliminar, dezembro de 2026. Os números abaixo são resultados históricos relatados na documentação técnica existente do projeto, não reproduções independentes realizadas para este repositório público. Os repositórios de origem permanecem separados. Os arquivos JSON brutos de benchmarks citados no README do Cortex não estavam presentes na árvore acessível durante esta revisão.

| ID | Documento de origem (interno) | Observação documentada | Escopo / limitação |
|---|---|---|---|
| C-01 | README Cortex, 18 out. 2026 | Suíte de interface: 943 aprovados, 18 ignorados, 6 timeouts; reexecução serial dos arquivos relacionados: 80/80 aprovados | Relatório histórico; não é novo teste da versão atual |
| C-02 | README Cortex, 25–26 out. 2026 | 57 testes Python aprovados; 135/135 testes Rust focados; 3/3 testes MCP; 15/15 testes de UI focados | Verificações históricas de componentes; não segurança ponta a ponta nem certificação |
| C-03 | README Cortex, 26 out. 2026 | Bateria de programação local MiniCPM-o 4.5 9B: 13/19 verificações, 2/5 tarefas, 51,21 minutos, 14 chamadas, 1.421 tokens de saída; nenhuma chamada remota de API relatada | Pequenas tarefas sintéticas na máquina de desenvolvimento; limitações relevantes de precisão e latência |
| C-04 | README Cortex, referência histórica Qwen 3.5 4B | 17/19 verificações e 4/5 tarefas antes da revelação dos casos falhos; 19/19 após feedback; 21,4 minutos relatados para cinco tarefas | Resultados corrigidos não são cegos; não comparáveis à capacidade geral de modelos em nuvem |
| B-01 | README Bridge, piloto local 0.1 | API local, acesso por token, roteamento local dedicado pelo Cortex e fluxo local de geração de imagens descritos | Piloto restrito a loopback; imagens condicionais; sem ensaio independente de integração nesta revisão |
| S-01 | README histórico e ARCHITECTURE.md do Simon | Interface desktop de voz, controles de tarefas e alternativa local de texto via Cortex documentados; rota histórica de voz usa provedor remoto | Arquitetura anterior sob identidade JARVIS, não prova da versão mais recente |

## 10 de dezembro de 2026 — revisão do pacote de evidências

O arquivo privado fornecido contém 120 entradas, incluindo manifesto SHA-256. Todas as 119 entradas do manifesto corresponderam aos hashes fornecidos. O SHA-256 do arquivo também coincidiu com os metadados do provedor de armazenamento. A verificação de integridade estabelece consistência dos arquivos, não validação independente das conclusões dos testes. Os testes abaixo foram registrados durante o desenvolvimento; não foram reexecutados nesta revisão. [Registros públicos selecionados e hashes](../evidence/README.md) estão disponíveis.

| ID | Arquivo comprobatório | Resultado registrado | Escopo e limitações |
|---|---|---|---|
| S-02 | [Regressão](../../../evidence/simon/regression.log), [UI](../../../evidence/simon/ui-check.log) | Seis execuções de regressão aprovadas em 24,0 s; 33 casos de renderização (11 superfícies × três larguras) verificados | Candidato Linux/Chromium e respostas controladas de modelo; sem aceitação nativa Windows |
| S-03 | [Trecho Faber](../evidence/simon/faber-excerpt.md) | Quatro testes aprovados; Piper Faber local produziu 4,1 s de PCM, primeira escrita em 326,3 ms | Destino de áudio de teste; não medição de alto-falante físico nem qualidade percebida |
| C-05 | [Log MCP](../../../evidence/cortex/mcp-retest.log) | Sete ferramentas MCP exercitadas contra Gateway local real; recuperação após checkpoint ausente | Workspace descartável, zero inferência; não verificação de UI nativa |
| C-06 | [Log texto/PNG](../../../evidence/cortex/text-png.log) | Solicitação de texto controlada, integridade de PNG e nova tentativa explícita após falha | Contrato de entrega de arquivo, não geração de imagem por IA verificada |
| B-02 | [Trecho pytest](../evidence/bridge/pytest-excerpt.md), [Recuperação](../../../evidence/bridge/recovery.log) | Dez testes do piloto aprovados; processo Gateway parado/reiniciado, Bridge retornou 503 e recuperou sem reexecução | Listener local real; inferência controlada; não aceitação final Windows |
| I-01 | [Log isolamento](../../../evidence/integration/isolation.log) | Quatro grupos PASS para identidade de cliente, solicitações simultâneas, nova tentativa explícita e separação de UI | Serviços locais reais e UI de navegador; saída de modelo controlada |
| S-04 | [Log 05C](../../../evidence/simon/05c.log) | Agendamento, cancelamento, recuperação e resultados persistentes | Bancada HTTP; zero POST de modelo |
| S-05 | [Log 05D](../../../evidence/simon/05d.log) | Memória opt-in, persistência, esquecimento e falhas de armazenamento | Bancada; Obsidian e aceitação nativa pendentes |

Um log integrado anterior de identidade registra uma asserção falha. O reteste de dezembro registra aprovações dentro do escopo de bancada; isso não estabelece que todas as versões implantadas estejam corrigidas. O marco histórico de 21/26 da Bridge não é uma nova contagem de aceitação. Inferência real offline na pilha congelada, áudio físico, aceitação nativa Windows, integração de provedores externos e implantação LAN segura permanecem em aberto. Geração local de imagens e vídeos por IA está excluída da aceitação no hardware de desenvolvimento atual.

As evidências fornecidas incluem gravação de interface candidata do Simon de 16,32 segundos e capturas, agora [publicadas](../media/README.md). Os PNGs do Cortex e Bridge reproduzem logs, não UI nativa. O arquivo bruto permanece privado. Relatório anterior do Simon registra falha de asserção legada da Agenda; as seis execuções de regressão posteriores foram aprovadas em seu próprio escopo, não como prova de todas as versões.

## O que ainda não está comprovado aqui

- Integração completa atual Cortex–Bridge–Simon no computador do usuário.
- Instalação atual dos executáveis Windows, implantação Linux ou operação LAN segura com múltiplos dispositivos.
- Economias medidas de energia ou água, economia de custo total ou garantia independente de segurança.
- Gravações atuais de UI nativa de Cortex/Bridge e demonstrações contínuas ponta a ponta com modelo real. Capturas candidatas, vídeo e logs de bancada selecionados do Simon estão publicados.

## Requisitos para futuras evidências

Para cada teste, retenha versão/commit, data, descrição do hardware e SO, modelo e modo de roteamento, entrada da tarefa (dados sintéticos), comportamento esperado, resultado observado, tempo decorrido e logs de apoio expurgados. Registre falhas e testes ignorados, além das aprovações. Evite publicar credenciais, dados pessoais, caminhos privados de arquivos ou detalhes internos de rede.

Um resultado só deve ser chamado de reprodução independente quando outra execução com o procedimento registrado realmente o verificar. Novas evidências podem substituir a referência histórica acima.
