[English](../../README.md) · [Português (Brasil)](../pt-BR/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [简体中文](../zh-Hans/README.md) · [हिन्दी](../hi/README.md) · [العربية](../ar/README.md) · [Bahasa Indonesia](../id/README.md) · [বাংলা](../bn/README.md) · [اردو](../ur/README.md) · [All languages](../README.md)

<p align="center"><img src="../../media/branding/research-banner.svg" alt="Cortex Bridge Simon — investigación de IA con prioridad local" width="100%"></p>

# Cortex · Bridge · Simon
**Infraestructura de IA con prioridad a la ejecución local para hogares y pequeñas empresas.**  
Investigación tecnológica independiente · Brasil · diciembre de 2026

[Portafolio técnico (PDF en inglés)](../../presentation/Research-Portfolio-v0.3.pdf) · [Evidencias](docs/evidence.md) · [Demostración](media/README.md) · [Hoja de ruta](docs/roadmap.md)

> Prototipo en fase de investigación. Hay pruebas de banco y mediciones históricas de software. El dispositivo dedicado, la LAN segura, la aceptación de extremo a extremo con modelos reales y los beneficios ambientales siguen sin verificarse.

## El ecosistema

Un equipo compacto bajo el control del usuario podría ejecutar localmente cargas de IA compatibles y atender dispositivos autorizados. Las rutas remotas opcionales se seleccionarían explícitamente. Investigamos el acceso, la privacidad y el rendimiento ambiental con calidad comparable de las tareas.

| Componente | Función | Evidencia |
|---|---|---|
| Simon | Asistente, conversación, agenda y controles de tareas | [Interfaz candidata y pruebas de banco](media/README.md) |
| Bridge | Servicio local autenticado y enrutamiento de clientes | [Piloto y registros de recuperación](evidence/README.md) |
| Cortex | Flujos de agentes, enrutamiento y Gateway | [MCP y entrega de archivos](evidence/README.md) |
| Dispositivo | Equipo comercial compacto | [Investigación propuesta](docs/roadmap.md); no construido |

## Demostración

[![Centro de control Simon](../../media/screenshots/Simon-01-Central.png)](media/README.md)

*Versión candidata de Simon, Linux/Chromium, 10 de diciembre de 2026. Se muestran conexiones no disponibles y no verificadas. No es un resultado de aceptación del ejecutable de Windows.*

[**Ver/descargar el vídeo original de 16,32 segundos**](../../media/demonstrations/Simon-interface-em-uso.mp4) · [Conversación](../../media/screenshots/Simon-02-Conversa.png) · [Panel rápido](../../media/screenshots/Simon-03-Painel.png)

El vídeo utiliza respuestas controladas de modelos. No demuestra inferencia en vivo ni reproducción física de audio.

## Resultados registrados

- Simon: 33 casos de renderizado (11 superficies × tres anchos); seis ejecuciones de regresión superadas.
- Cortex: siete herramientas MCP probadas contra un Gateway local real; cero inferencia en esa repetición.
- Bridge: diez pruebas piloto superadas; recuperación registrada de HTTP 503 sin repetición automática.
- Integración: cuatro grupos PASS registrados para identidad, solicitudes simultáneas, reintento y separación de la interfaz con salidas controladas.

[Registros seleccionados y procedencia](evidence/README.md) · [Registro completo de evidencias](docs/evidence.md). Las pruebas no se repitieron durante esta revisión documental.

## Preguntas de investigación

**Acceso:** ¿menor coste total con calidad comparable? **Privacidad:** ¿los flujos sensibles compatibles permanecen locales con autorización explícita de enrutamiento? **Medio ambiente:** ¿en qué condiciones son menores los impactos asociados a electricidad y agua por tarea exitosa? Son hipótesis de investigación, no ahorros verificados.

## Documentación

| Documento | Finalidad |
|---|---|
| [Arquitectura](docs/architecture.md) | Topología histórica, de banco y propuesta |
| [Estado](docs/status.md) · [Validación](docs/validation-plan.md) | Matriz de capacidades y protocolo de aceptación |
| [Seguridad](docs/privacy-security.md) · [Sostenibilidad](docs/sustainability.md) | Modelo de amenazas y metodología de medición |
| [Hoja de ruta](docs/roadmap.md) · [Presupuesto](docs/budget.md) | Plan de investigación de seis meses y costes indicativos |
| [Trabajos relacionados](docs/related-work.md) · [Riesgos](docs/risks.md) | Posicionamiento y limitaciones |
| [Atribución](docs/attribution.md) · [Referencias](docs/references.md) | Bases de terceros y fuentes externas |
| [Portafolio](presentation/README.md) · [Historial](CHANGELOG.md) | PDF congelado e historial documental |

## Procedencia

Mantenido bajo Zulbrol. Desarrollo individual asistido por IA; aproximadamente seis meses y diez horas semanales son estimaciones comunicadas por el desarrollador. El software y los modelos existentes conservan sus respectivas licencias. Este repositorio contiene documentación pública y evidencias seleccionadas, no código fuente privado, credenciales ni el archivo completo de evidencias.

Este portafolio técnico asistido por IA no es una propuesta de financiación redactada por el solicitante. Confirme las reglas de la institución antes de enviar o enlazar material de apoyo.

[Checkpoint del 12/12/2026](docs/checkpoint-2026-12-12.md)
