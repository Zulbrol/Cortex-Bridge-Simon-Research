[Original EN](../../../../../evidence/simon/memory-r02/README.md) · [PT-BR](../../../../../evidence/simon/memory-r02/LEIA-ME.pt-BR.md)

# Simon R02 — memoria de conversación y Obsidian

Pruebas de banco reproducidas el 11/12/2026 (UTC): el host Python y SQLite reales conservaron datos tras reinicio, seleccionaron hechos relevantes y comprobaron corrección, olvido, desactivación y límites. La interfaz habilitó la memoria y envió el contexto relevante tras reinicio; se usó un doble de Bridge, sin inferencia Qwen. En una bóveda sintética se crearon dos notas Markdown y un enlace real; se verificaron cambio de nombre, olvido, protección contra sobrescritura y conservación de notas ajenas. p95 de búsqueda: 1,85 ms (80 hechos, 300 consultas), sin generación.

Windows: el operador informó que R02 se instaló junto a la versión anterior; después de reiniciar recordó un dato de identidad y el sensor de lluvia al usar el nombre registrado. Un error ortográfico provocó una aclaración; tras olvidar el proyecto no devolvió el dato. Confirmó el grafo de dos notas en Obsidian. No hay registro Windows reproducible independientemente.

Pendientes: tolerancia a errores ortográficos, voz física natural (calidad rechazada), latencia del modelo real, aceptación completa de Windows, auditoría de rutas offline y benchmark de generación de imágenes.

## Pruebas originales / alcance

- [HTTP](../../../../../evidence/simon/memory-r02/memoria_http.log)
- [UI → Bridge](../../../../../evidence/simon/memory-r02/memoria_conversa.log)
- [Obsidian](../../../../../evidence/simon/memory-r02/obsidian_memory.log)
- [Scope](../../../../../evidence/simon/memory-r02/scope.txt)

Windows build SHA-256: `998ed07e305549e23c9d35b32b37d04be7ab09a22f15c61cbf2cdcba630c3ac8`.
