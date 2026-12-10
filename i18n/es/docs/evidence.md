[English / original](../../../docs/evidence.md) · [Español](../README.md) · [Idiomas](../../README.md)

# Registro de evidencias técnicas

Estado: revisión documental preliminar, diciembre de 2026. Las cifras siguientes son resultados históricos comunicados en la documentación técnica existente del proyecto, no reproducciones independientes realizadas para este repositorio público. Los repositorios originales permanecen separados. Los JSON brutos de benchmarks citados en el README de Cortex no estaban presentes en el árbol accesible durante esta revisión.

| ID | Documento fuente (interno) | Observación documentada | Alcance / limitación |
|---|---|---|---|
| C-01 | README Cortex, 18 oct. 2026 | Suite de interfaz: 943 aprobadas, 18 omitidas, 6 timeouts; repetición serial de archivos relacionados: 80/80 aprobadas | Informe histórico, no nueva prueba de la versión actual |
| C-02 | README Cortex, 25–26 oct. 2026 | 57 pruebas Python aprobadas; 135/135 pruebas Rust específicas; 3/3 MCP; 15/15 UI específicas | Verificaciones históricas de componentes; no seguridad integral ni certificación |
| C-03 | README Cortex, 26 oct. 2026 | Batería local de programación MiniCPM-o 4.5 9B: 13/19 verificaciones, 2/5 tareas, 51,21 minutos, 14 llamadas, 1.421 tokens de salida; ninguna llamada API remota declarada | Pequeñas tareas sintéticas en el equipo de desarrollo; limitaciones relevantes de precisión y latencia |
| C-04 | README Cortex, referencia histórica Qwen 3.5 4B | 17/19 verificaciones y 4/5 tareas antes de revelar fallos; 19/19 tras feedback; 21,4 minutos declarados para cinco tareas | Los resultados corregidos no son ciegos; no comparables con capacidad general de modelos en nube |
| B-01 | README Bridge, piloto local 0.1 | API local, acceso por token, enrutamiento local dedicado mediante Cortex y flujo local de generación de imágenes descritos | Piloto solo loopback; imágenes condicionadas; sin ensayo independiente de integración en esta revisión |
| S-01 | README histórico y ARCHITECTURE.md de Simon | Interfaz de escritorio por voz, controles de tareas y alternativa local de texto mediante Cortex documentados; ruta histórica de voz usa proveedor remoto | Arquitectura anterior bajo JARVIS, no prueba de la versión más reciente |

## 10 de diciembre de 2026 — revisión del paquete de evidencias

El archivo privado suministrado contiene 120 entradas, incluido su manifiesto SHA-256. Las 119 entradas del manifiesto coincidieron con sus hashes. El SHA-256 del archivo también coincidió con los metadatos del proveedor de almacenamiento. La comprobación de integridad establece consistencia de archivos, no validación independiente de las conclusiones. Las pruebas siguientes se registraron durante el desarrollo; no se repitieron en esta revisión. Están disponibles los [registros públicos seleccionados y hashes](../evidence/README.md).

| ID | Archivo de evidencia | Resultado registrado | Alcance y limitaciones |
|---|---|---|---|
| S-02 | [Regresión](../../../evidence/simon/regression.log), [UI](../../../evidence/simon/ui-check.log) | Seis ejecuciones de regresión aprobadas en 24,0 s; 33 casos de renderizado (11 superficies × tres anchos) verificados | Candidato Linux/Chromium y respuestas controladas de modelos; sin aceptación nativa Windows |
| S-03 | [Extracto Faber](../evidence/simon/faber-excerpt.md) | Cuatro pruebas aprobadas; Piper Faber local produjo 4,1 s PCM, primera escritura a 326,3 ms | Destino de audio de prueba; no medición de altavoz físico ni calidad percibida |
| C-05 | [Registro MCP](../../../evidence/cortex/mcp-retest.log) | Siete herramientas MCP ejercitadas contra Gateway local real; recuperación tras checkpoint ausente | Workspace desechable, cero inferencia; no verificación de UI nativa |
| C-06 | [Registro texto/PNG](../../../evidence/cortex/text-png.log) | Solicitud de texto controlada, integridad PNG y reintento explícito tras fallo | Contrato de entrega de archivos, no generación de imágenes por IA verificada |
| B-02 | [Extracto pytest](../evidence/bridge/pytest-excerpt.md), [Recuperación](../../../evidence/bridge/recovery.log) | Diez pruebas piloto aprobadas; proceso Gateway detenido/reiniciado, Bridge devolvió 503 y recuperó sin repetición | Listener local real; inferencia controlada; no aceptación final Windows |
| I-01 | [Registro aislamiento](../../../evidence/integration/isolation.log) | Cuatro grupos PASS de identidad, solicitudes simultáneas, reintento explícito y separación de UI | Servicios locales reales y UI de navegador; salida de modelo controlada |
| S-04 | [Registro 05C](../../../evidence/simon/05c.log) | Programación, cancelación, recuperación y resultados persistentes | Banco HTTP; cero POST de modelo |
| S-05 | [Registro 05D](../../../evidence/simon/05d.log) | Memoria opt-in, persistencia, olvido y fallos de almacenamiento | Banco; Obsidian y aceptación nativa pendientes |

Un registro integrado anterior de identidad contiene una aserción fallida. La repetición de diciembre registra aprobaciones dentro de su alcance de banco; no demuestra que todas las versiones desplegadas estén corregidas. El hito histórico 21/26 de Bridge no es un nuevo recuento de aceptación. La inferencia offline real sobre la pila congelada, audio físico, aceptación nativa Windows, integración de proveedores externos y LAN segura siguen abiertos. La generación local de imágenes y vídeos por IA queda excluida de la aceptación en el hardware de desarrollo actual.

La evidencia suministrada incluye una grabación de 16,32 segundos de la interfaz candidata de Simon y capturas, ahora [publicadas](../media/README.md). Los PNG de Cortex y Bridge reproducen registros, no UI nativa. El archivo bruto sigue privado. Un informe anterior de Simon registra una aserción fallida de Agenda heredada; las seis regresiones posteriores se aprobaron dentro de su propio alcance, no como prueba de todas las versiones.

## Lo que todavía no está demostrado aquí

- Integración completa actual Cortex–Bridge–Simon en el ordenador del usuario.
- Instalación actual de ejecutables Windows, despliegue Linux o funcionamiento LAN seguro multidispositivo.
- Ahorros medidos de energía o agua, ahorro de coste total o garantía de seguridad independiente.
- Grabaciones actuales de UI nativa Cortex/Bridge y demostraciones continuas de extremo a extremo con modelo real. Se publican capturas candidatas, vídeo y registros de banco seleccionados de Simon.

## Requisitos para futuras evidencias

Por prueba, conservar versión/commit, fecha, hardware y SO, modelo y modo de enrutamiento, entrada (datos sintéticos), comportamiento esperado, resultado observado, tiempo transcurrido y registros de apoyo expurgados. Registrar fallos y pruebas omitidas además de aprobaciones. Evitar publicar credenciales, datos personales, rutas privadas o detalles internos de red.

Un resultado solo debe considerarse reproducido independientemente cuando otra ejecución con el procedimiento registrado lo verifique realmente. Nuevas evidencias pueden sustituir la referencia histórica.
