[English / original](../../../docs/privacy-security.md) · [Español](../README.md) · [Idiomas](../../README.md)

# Privacidad y seguridad

Las amenazas incluyen dispositivos LAN no confiables, proveedores comprometidos, documentos maliciosos, enrutamiento involuntario, credenciales robadas, repetición de solicitudes y compromiso del equipo. La guía de confianza cero NIST [4](references.md) no concede confianza solo por la ubicación en la red.

| Área | Controles y validación propuestos |
|---|---|
| Identidad | Clientes autenticados, mínimo privilegio, credenciales revocables y aislamiento |
| Transporte | Cifrado autenticado para LAN; endpoints administrativos privados |
| Enrutamiento | Política solo local que bloquea ante fallo; destino remoto y consentimiento explícitos |
| Herramientas | Límites del workspace y privilegios separados; confirmación de operaciones sensibles |
| Almacenamiento | Controles de retención/eliminación, secretos y copias protegidos |
| Memoria | Opt-in explícito; sin memoria no seleccionada ni captura oculta de conversaciones |
| Recuperación | Timeouts limitados, reintento explícito, sin repetición automática de efectos inciertos |
| Auditoría | Registros de ruta y resultado sin contenidos personales ni secretos |

Las comprobaciones de banco no son certificación de seguridad ni prueba de penetración. El shell histórico de Cortex no es un sandbox del SO. El diseño LAN final sigue propuesto. No publicar detalles explotables, credenciales ni registros personales en issues públicas.
