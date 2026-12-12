[Original em inglês](../../../docs/status.md) · [Português (Brasil)](../README.md)

# Matriz de capacidades e aceitação

Estado documentado na revisão de evidências de 10 de dezembro. Como os testes abrangem versões candidatas diferentes, não há uma porcentagem geral de conclusão verificável.

| Capacidade | Estado | Escopo / lacuna |
|---|---|---|
| Inferência local Cortex | Histórico | Medições de outubro; falta repetir os testes com versões fixadas de todos os componentes |
| MCP Cortex | Bancada aprovada | Sete ferramentas, Gateway real, sem inferência |
| Interface nativa Cortex | Parcial | Entrega controlada de arquivos; gravação Windows pendente |
| Serviço local e autenticação do Bridge | Bancada / histórico | Pacote final da versão atual ainda pendente |
| Recuperação Bridge | Bancada aprovada | HTTP 503 e recuperação sem repetição, modelo controlado |
| Isolamento de clientes | Bancada aprovada | Falha de verificação anterior preservada como registro histórico; aceitação final pendente |
| Interface do Simon | Bancada aprovada | 11 telas ou painéis × três larguras |
| Agenda e memória Simon | Bancada aprovada | 05C/05D; sem prova de inferência real |
| Voz Simon | Parcial | Piper gerou áudio PCM em um destino de teste; faltava, nesse conjunto de evidências, validar microfone e alto-falante reais |
| Memória Simon integrada ao Obsidian | Em aberto | Neste conjunto de evidências, faltava comprovar arquivos, vínculos, alterações e exclusões em um cofre |
| HUD/WebView2 nativo Simon | Em aberto | Escala, foco, sobreposição e áudio Windows |
| Integração offline real | Em aberto | Todos os clientes em versão congelada, modelo local real |
| Codex e APIs externas | Em aberto | Chamadas reais, elegibilidade e política de custos |
| Bridge V1 completa | Em aberto | 21/26 histórico não é contagem atual de aceitação |
| Geração local de imagem/vídeo | Excluída no PC atual | Entrega de PNG não é geração de IA |
| Equipamento dedicado para a rede local | Proposto | Hardware e testes autorizados multidispositivo |
| Economia de energia, água e custo | Hipóteses | Medições comparativas pendentes |

Próximos passos registrados: fixar as versões integradas, executar os testes de aceitação no Windows, comprovar inferência real sem internet, validar o áudio e a integração da memória com o Obsidian, conferir os requisitos da versão atual do Bridge V1 e, por fim, validar o equipamento dedicado. Exibir uma opção na interface não comprova que a função opera.

**Atualização de 11 de dezembro: Simon R02.** Os [testes de memória e as observações no Windows](../../../evidence/simon/memory-r02/LEIA-ME.pt-BR.md) registram a instalação, a recuperação e o esquecimento de fatos após reabrir o aplicativo, e o grafo com duas notas no Obsidian. Esses resultados são parciais. A qualidade da voz e a validação completa no Windows continuam em aberto. A matriz acima preserva o estado documentado em 10 de dezembro.

## 12 de dezembro — checkpoint relatado

O [handoff de 12/12](checkpoint-2026-12-12.md) relata testes parciais no Windows instalado, Bridge/Qwen, fila, Agenda, MCP, rotas, memória e anexos. Faltam registros comprobatórios; a matriz anterior continua histórica. Aceite visual nativo em dois monitores, uso prolongado, aceite completo em versões fixadas, auditoria de rede e validação ambiental permanecem em aberto. Sem percentual geral ou versão final.
