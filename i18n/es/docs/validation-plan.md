[English / original](../../../docs/validation-plan.md) · [Español](../README.md) · [Idiomas](../../README.md)

# Protocolo de validación del prototipo

Objetivos propuestos de aceptación de ingeniería; no se afirma ninguna ejecución nueva. Congelar versiones, hashes de paquetes, SO, hardware, modelo/runtime, datos de prueba, comandos y resultados esperados. Utilizar perfiles desechables y entradas sintéticas. Conservar fallos/omisiones y rollback.

| ID | Experimento | Objetivo inicial de aceptación |
|---|---|---|
| A1 | Inicio/reinicio nativo | Versión exacta y rollback confirmados |
| A2 | Inferencia local real | Al menos diez solicitudes fijas; salidas reales; cero solicitudes externas no autorizadas |
| A3 | Aislamiento y recuperación | Sin contenido entre sesiones ni repetición automática de solicitudes inciertas |
| A4 | Audio/HUD | Diez ensayos repetidos con micrófono/altavoz físicos; registrar clipping, interrupción, latencia y escala |
| A5 | Memoria persistente | CRUD opt-in, reinicio, aislamiento, sin memoria no seleccionada en payload |
| A6 | Obsidian | Vault desechable: registros/enlaces reales, ediciones y eliminación; documentar dirección de sincronización |
| A7 | Rutas remotas | Elegibilidad y autorización de coste explícitas; sin alternativa de pago silenciosa |
| A8 | Bridge V1 | Asociar todos los requisitos aplicables a evidencia de versión congelada |

## Dispositivo

Seleccionar equipo compatible tras comprobar runtime, SO, RAM, drivers y precio. Probar al menos dos clientes LAN autorizados simultáneos, transporte cifrado autenticado, rechazo de clientes desconocidos/revocados e interrupción del servicio. Sin exposición descontrolada de API administrativa.

## Experimentos comparativos

Usar al menos 20 tareas distintas y tres repeticiones por condición cuando sea viable. Comparar criterios de corrección equivalentes, no solo recuentos iguales de tokens. Registrar resultados, contexto, latencia, arranque frío/caliente, tokens, consumo en reposo, Wh medidos en enchufe por tarea exitosa y fallos. Rastrear coste incluyendo amortización y electricidad. No inventar valores de energía/agua de nube no disponibles.

Cada evidencia debe incluir fecha, versión, entorno, procedimiento, resultados esperados y observados, tiempo, hash de origen y limitaciones. La reproducción independiente requiere una ejecución real nueva.
