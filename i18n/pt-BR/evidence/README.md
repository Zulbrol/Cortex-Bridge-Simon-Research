[Original em inglês](../../../evidence/README.md) · [Português (Brasil)](../README.md)

# Proveniência das evidências

O pacote contém 120 entradas, incluindo o manifesto. As 119 entradas enumeradas no manifesto corresponderam aos hashes informados. SHA-256 do arquivo privado: `1cb15829dc3bb15a01d7c8745488b45eef4ae22df3c9923b9f7a44f98183f735`. Os registros selecionados vieram do pacote fornecido; os testes não foram reexecutados. Os trechos do Faber e do Bridge omitem os caminhos presentes em avisos.

| Registro | SHA-256 |
|---|---|
| [Cortex MCP](../../../evidence/cortex/mcp-retest.log) | `8773dcfb88e259e01d3d8d328e6fe5b60fcdeaec0e6866760e6501bd5ef0e2de` |
| [Cortex texto/PNG](../../../evidence/cortex/text-png.log) | `8ee906d6c9ec868d24ac1034c4415e6c78643cfce94e70c48eaed762bfce25d7` |
| [Recuperação Bridge](../../../evidence/bridge/recovery.log) | `a911811d0800dbb07352165086f3c09ae185922ddb325bade03df4294d8d7009` |
| [Trecho pytest Bridge](bridge/pytest-excerpt.md) | `efcdb0ebbe88feee98e10c204b6de728339e21b2519fa3b3293a9b3e3b6bdf4a` |
| [UI Simon](../../../evidence/simon/ui-check.log) | `98fbbf47f58f9ea635712b3858ae7bbf3b6d0caf9739f874a890320862bf808a` |
| [Regressão Simon](../../../evidence/simon/regression.log) | `dd037892017ced177b14f4a7f373f75a0ac50af65240b081d177cac6cf1459dd` |
| [Trecho Faber Simon](simon/faber-excerpt.md) | `1d6087140bded5b92b213de3e8401e611636ec49f5cc5e7afc8b6461eda8e88a` |
| [Simon 05C](../../../evidence/simon/05c.log) | `59d261b732b2c9eb62d0a92198e321bcfb1b684604b0b9bb1404a1550ab1cc95` |
| [Simon 05D](../../../evidence/simon/05d.log) | `f6ec21d79a8a1a2dc9825895e9a5c8300b8f17c0fb2c09d608c427ca91fbb8fa` |
| [Isolamento](../../../evidence/integration/isolation.log) | `68968ece189336e45fc3f7174105e6f7077ca6a370c6c6001e71f176e6b7cf74` |

[Manifesto SHA-256 de mídias e PDF](../../../evidence/SHA256SUMS.txt) (caminhos relativos à raiz do repositório). [Limitações das evidências](../docs/evidence.md). Os trechos traduzidos são explicativos. Nesses dois casos, o hash identifica o registro integral de origem, não o trecho. Para texto/PNG do Cortex, o hash acima foi recalculado usando o log bruto publicado.

A atualização do Simon R02 tem [registros de bancada e observações separadas no Windows](../../../evidence/simon/memory-r02/LEIA-ME.pt-BR.md).
