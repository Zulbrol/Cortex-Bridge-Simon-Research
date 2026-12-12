[English](../../../docs/checkpoint-2026-12-12.md) · [Português (Brasil)](../README.md) · [Idiomas](../../README.md)

# Checkpoint de desenvolvimento — 12/12/2026

> **Relato técnico de handoff, não evidência independente.** Resultados informados na transferência de trabalho de 12/12/2026. Não foram reexecutados nesta revisão. A árvore pública de referência não contém os logs, capturas ou hashes de pacotes correspondentes ao R05. O pacote complementar foi posteriormente verificado localmente; suas mídias binárias não estão publicadas aqui. Não se declara uma versão final.

Ambiente informado: Simon Crystal Windows, Moldura R05; Bridge instalado localmente; Cortex/Goose nativo; perfil local Qwen. Hardware, versões exatas dos demais componentes, parâmetros do modelo e horários individuais dos testes não fornecidos. A data identifica o checkpoint, não necessariamente cada execução.

## CP12-01 — Simon: respostas rápidas e voz

- Catálogo local: 5.206 formas de pedir respostas rápidas, preservando todas as 1.210 anteriores. São variantes de solicitação, não 5.206 respostas únicas. Calculadora determinística PT-BR separada.
- Teste HTTP de uma conversão: 49 ms, sem modelo.
- Reconhecimento de voz: corrigida a interrupção de um pedido após uma pausa curta na saudação.
- Áudio local da saudação chegou ao dispositivo em cerca de 58 ms de mediana após reconhecimento, em teste silencioso. Não é latência acústica fim a fim nem avaliação de qualidade; tamanho da amostra não informado.

## CP12-02 — Bridge local e concorrência

| Medição relatada | Método e limite |
|---|---|
| 54,218 → 7,156 s | Seguimento controlado no mesmo Windows, resposta correta, contexto preservado. |
| 3,391–3,922 s | Três seguimentos reais via Bridge após instalação, Qwen aquecido. |
| ~170 ms | Recusa local concorrente, explicitando que a solicitação não iniciou; Cortex repetiu com sucesso depois. |

Simon e Cortex compartilham o processo Bridge, com um slot Qwen. Segundo o relato, perguntas não foram encaminhadas a outros serviços. Não implica inferência simultânea ou auditoria independente de tráfego. Leitura fria de histórico continua lenta. Não comparar com benchmarks de nuvem ou prometer latência universal.

## CP12-03 — Fila real e Agenda

- Leitura autenticada por identidade no Simon, somente metadados próprios, sem conteúdo/resultados de outros apps; vazio distinto de indisponível; histórico local separado.
- Agenda interna: CRUD, cancelamento e reinício em banco descartável. Com relógio real, disparou GET de saúde do Bridge local; diagnóstico em Atividade, Operações e Auditoria.
- Agenda não executa tarefas genéricas. Não é prova de segurança ou concorrência abrangentes.

## CP12-04 — Cortex → Bridge MCP

Integração instalada por stdio, três operações somente leitura: saúde, modelos e uso do próprio Cortex. Testada, conforme relato, no cliente Goose nativo com perfil isolado e Bridge instalado. Não é MCP do Codex; sem escrita, delegação ou cancelamento.

## CP12-05 — Painel e rotas

Credencial, verificação e ativação explícita são distintas. Qwen local não requer chave; ativação local testada com saúde do serviço real e banco descartável.

Gemini, Gemini CLI e OpenRouter não estão ativos neste perfil. Rotas externas desativadas, sem fallback externo oculto segundo o relato. Provedores futuros dependem de elegibilidade segundo seus termos, autorização e testes pendentes. Sem dados de conta. Auditoria independente de tráfego pendente.

## CP12-06 — Memória, Obsidian, mapas e anexos

- Memória ativa e sincronização com cofre Obsidian descartável: corrigida saudação antes do nome; persistência em sessão nova; aproximação de grafias Faroal/Foroal sem misturar nomes ambíguos; esquecimento remove nota e vínculo. Algumas verificações examinam contexto enviado, não inferência.
- Grafo de memórias distinto do mapa de rota observada Simon → Bridge → rota privada: 3 nós, 2 arestas, 0 arestas na desconexão simulada, Edge a 390 px.
- TXT sintético lido pelo Qwen real em 24,45 s. Inválidos, remoção e reenvio sem duplicação testados; aviso UTF-8 em português corrigido. Não comprova todos os formatos.

## CP12-07 — Aceite parcial

- Executável instalado: `--ui-test` e `--ui-test-hud` retornaram código 0; três reaberturas sem processo órfão. WinError 10053 no log ao sair de tela tratado e retestado, segundo o relato.
- Edge isolado com assets instalados: busca centralizada e compositor sem salto em 1440×900 e 960×680.
- Aceite visual nativo nos dois monitores e uso prolongado completo ainda não fechados. Qualidade de voz, latência acústica, aceite integrado em versões fixadas, auditoria de rede, LAN segura e medições ambientais continuam em aberto. Geração local de imagem/vídeo fora do aceite neste hardware. Sem versão final.

## CP12-08 — Complemento: capturas e ensaio prolongado no Edge isolado

O complemento do handoff descreve três capturas da interface instalada no Windows: Memória com mapa separado do Bridge, detalhe da rota local privada e barra lateral recolhida. Nomes e vínculos de memória são fictícios, de banco descartável; o estado do Bridge vem, segundo o relato, de consultas locais reais somente de leitura. O navegador forneceu conversões WebP, não os PNGs originais.

O ensaio prolongado no Edge isolado teria aprovado 7 ciclos em 100,2 s, nos tamanhos simulados 1440×1000 e 960×740, verificando os grafos e a transição da lateral. São dimensões distintas dos testes anteriores de 1440×900 e 960×680. Não valida WebView2 nativo de forma prolongada, DPI real em dois monitores, inferência ou aceite final.

**Revisão do pacote complementar (12 de dezembro).** O arquivo `Evidencias-Simon-R05-20261212.zip` (1.523.171 bytes) foi acessado no ambiente de trabalho. Seu SHA-256 coincidiu com o informado: `991231489d9e9479dcbc65bb9be74f3d024d1ea33fc1a867c441f79ea35de2be`. Os quatro hashes das mídias coincidiram com o LEIA-ME.md interno, cujo próprio SHA-256 é `0bf1d3d0396836ea48fd0d27a69cb5fd60204a41b04413760d7f3260c2288259` (1.347 bytes). Os PNGs foram decodificados (1440×1000, 980×144, 1440×1000, respectivamente; RGB; sem chaves de metadados reportadas pelo decodificador). FFprobe confirmou um único fluxo VP8, 1280×900, 25 fps, duração 10,320 s e ausência de faixa de áudio. A inspeção visual das três capturas e de quadros amostrados do vídeo mostrou os grafos separados, três memórias sintéticas/dois vínculos, estados da lateral e indicação da rota privada. Não foram observados dados pessoais evidentes nas imagens inspecionadas. Isso comprova consistência das mídias e a interface observável, não as afirmações de rede subjacentes, as asserções dos sete ciclos, inferência, aceite nativo WebView2 ou DPI físico. O teste de 7 ciclos/100,2 s continua relatado, distinto da gravação curta.

| Arquivo original do ZIP | Bytes | SHA-256 |
|---|---:|---|
| `simon-01-memoria-e-rota.png` | 342790 | `3585a94474ded8bc163b6655c004d20fd94e3d313d6e3ce0ac3313367fcc2613` |
| `simon-02-rota-bridge.png` | 29070 | `4f3e7ae37e3438744243faf12bb0a00227a0d37f5e9dbf042b20c61bc242c32e` |
| `simon-03-barra-recolhida.png` | 312100 | `adf30331d89b67c179ba154e9b7ffd5dd3abdb40ce58e9e9458937769c8c32f8` |
| `simon-windows-memoria-bridge.webm` | 864716 | `82671624ec2ecd8d737ad0d26e8df747c734c5e2906891d1af6b526013e9889f` |


Esses hashes identificam **somente os arquivos originais verificados localmente**, não prévias WebP da conversa nem arquivos hospedados no GitHub. A interface de transferência não aceita diretamente os arquivos binários locais verificados; PNGs, WebM e ZIP não foram publicados. Apenas este registro documental de proveniência é incluído. Falta enviar os originais sanitizados com verificação dos bytes após publicação, além do log do ensaio prolongado, asserções por ciclo e método de cronometragem. Não se atribuem novas entradas ao manifesto público de arquivos.

## Material comprobatório necessário

Solicitações de arquivos, não arquivos existentes. Sanitizar antes de compartilhar: sem chaves, e-mails, conversas privadas, caminhos pessoais, dados de conta ou detalhes internos de rede. Usar dados sintéticos.

| ID | Material |
|---|---|
| CP12-01 | Contagem/exportação das variantes e comparação com catálogo anterior; log HTTP temporizado; teste de pausa e amostras de tempo até dispositivo (N, mediana, método). |
| CP12-02 | Logs pareados 54,218/7,156 s e três seguimentos com entradas/saídas sintéticas, correção, contexto, estado frio/quente; recusa/retry por cliente e prova de rota/slot. |
| CP12-03 | Testes de identidade/metadados, vazio/indisponível; CRUD, reinício, cancelamento e GET real da Agenda; registros de Atividade, Operações e Auditoria. |
| CP12-04 | Transcrição sanitizada stdio no Goose isolado, lista das três operações e resultados; identificação do Bridge instalado. |
| CP12-05 | Logs de saúde, ativação explícita, rotas desativadas; captura sanitizada do painel; auditoria de saída de rede. |
| CP12-06 | Logs separados de contexto e inferência; cofre sintético antes/depois do esquecimento; imagens dos dois grafos a 390 px; log TXT temporizado e inválidos/reenvio. |
| CP12-07 | Versões e hashes dos pacotes, ambiente/hardware, comandos; saídas CLI, registros de processos/reabertura e reteste 10053; capturas Edge nas duas resoluções, gravação nativa dos dois monitores; ensaio prolongado e áudio físico. |

Para cada material: data/hora/fuso, versão/commit real, SO, hardware, modelo/rota, método, resultado esperado/observado, duração, amostra, falhas e limites. Hashes somente após recebimento. Não confundir teste controlado, contexto transmitido e inferência real.

## Referências históricas

[Matriz de aceite](status.md) · [Registro de evidências](evidence.md) · [Arquitetura](architecture.md) · [R02: logs anteriores](../../../evidence/simon/memory-r02/LEIA-ME.pt-BR.md) · [Validação](validation-plan.md) · [Mídias históricas](../media/README.md).

Essas referências não comprovam R05. PDFs, logs, mídias e manifestos históricos permanecem intactos.
