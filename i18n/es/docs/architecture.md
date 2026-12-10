[English / original](../../../docs/architecture.md) · [Español](../README.md) · [Idiomas](../../README.md)

# Arquitectura y límites de los datos

## Referencia histórica

```mermaid
flowchart LR
    S[Simon histórico] -. Alternativa local de texto .-> G[Cortex Gateway]
    S -. Voz remota .-> R[Proveedor de nube]
    C[Cortex escritorio] --> G
    B[Piloto Bridge loopback] --> G
    G --> L[Runtime local]
    G -. Ruta configurada .-> R
```

Es el diseño documentado anteriormente, no una evidencia de la última versión integrada.

## Banco de diciembre

```mermaid
flowchart LR
    S[Simon candidato / Chromium] --> B[Listener Bridge]
    B --> G[Gateway local]
    C[Cliente de prueba Cortex] --> G
    M[Herramientas MCP] --> G
    G --> T[Inferencia controlada de prueba]
    S -. Banco separado .-> P[Piper PCM / destino de prueba]
```

Las pruebas registradas de aislamiento, recuperación y herramientas corresponden a candidatos de banco, no necesariamente a la misma revisión. La repetición MCP no incluyó inferencia. La síntesis local de voz se probó por separado. Véanse las [evidencias](evidence.md).

## Dispositivo propuesto

```mermaid
flowchart LR
    D[Clientes LAN autorizados] --> A[Acceso autenticado]
    subgraph Host[Equipo compacto propuesto]
    A --> S[Simon]
    S --> B[Bridge]
    B --> C[Cortex y Gateway]
    C --> L[Inferencia local]
    C --> M[Almacenamiento local]
    end
    C -. Solicitudes remotas aprobadas explícitamente .-> R[Servicios de nube opcionales]
```

El dispositivo no necesita sustituir al router. El SO, hardware y protocolo de acceso están por seleccionar. Mantener privados los endpoints administrativos; una red local no constituye un límite de confianza por sí sola.

| Datos | Política prevista | Validación |
|---|---|---|
| Prompts y adjuntos | Locales cuando se seleccionen; sin alternativa remota silenciosa | Banco controlado; prueba de salida de datos con modelo real pendiente |
| Memoria | Selección explícita, persistencia local, eliminación | Banco 05D; Obsidian pendiente |
| Credenciales | Almacén local protegido; nunca en registros | Tokens sintéticos; revisión final pendiente |
| Resultados de tareas | Aislamiento de sesiones y reintento explícito | Banco aprobado; integración nativa pendiente |
| Llamadas externas | Autorización explícita del destino y coste | Integración con proveedores pendiente |

Véanse [seguridad](privacy-security.md) y [validación](validation-plan.md).
