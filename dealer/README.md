# Equipo de agentes del dealer

Los agentes están en `.claude/agents/`. Abre una sesión de Claude Code en este repositorio y pide, por ejemplo: "Usa el agente legal-georgia para revisar mi renovación".

| Departamento | Agente | Ejemplo |
|---|---|---|
| Gerencia | `gerente-general` | "Arma mi plan de los próximos 30 días" |
| Compras | `compras-inventario` | "¿Cuánto pujo por esta van?" |
| Taller y postventa | `servicio-postventa` | "¿Qué reparo antes de venderla?" |
| Diagnóstico mecánico | `diagnostico-mecanico` | "Hace tic-tic en frío, ¿qué reviso?" |
| Ventas | `ventas` | "El cliente dice que está cara" |
| Marketing | `marketing` | "Haz el anuncio de esta unidad" |
| F&I | `financiamiento-clientes` | "Estructura este trato con $3,000 de enganche" |
| Títulos | `titulos-registracion` | "Vendí hoy, ¿qué fechas tengo?" |
| Recursos humanos | `recursos-humanos` | "Arma un plan de comisiones para un vendedor" |
| Legal: dealers | `legal-dealers` | "Revisa este anuncio" |
| Legal: Georgia | `legal-georgia` | "¿Estoy listo para una inspección?" |
| Finanzas: taxes | `finanzas-impuestos` | "¿Qué puedo deducir este año?" |
| Finanzas: estrategia | `finanzas-estrategia` | "¿Me conviene un floor plan?" |

- `reglas.md`: reglas que siguen todos.
- `referencia-legal-fiscal.md`: datos investigados, con su nivel de confirmación. Revísala cada enero y julio.

Los agentes orientan y preparan borradores. Un abogado de Georgia y un CPA deben revisar las decisiones legales y fiscales importantes.

## Usarlos en el chat normal

`python3 dealer/generar_plugin.py <carpeta>` crea el plugin `equipo-dealer` con los mismos especialistas como skills. Sube el número de `VERSION` y vuelve a generarlo cuando cambies un agente, las reglas o la referencia.

## BHPH

`dealer/bhph/` tiene las instrucciones para tres proyectos de Claude, la referencia legal, un borrador de políticas y `BHPH-herramientas.xlsx`. La copia del libro en este repositorio es solo la plantilla: no subas aquí la versión con cuentas reales.
