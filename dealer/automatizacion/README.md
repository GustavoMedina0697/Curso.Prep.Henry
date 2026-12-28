# Leads a WhatsApp con tu autorización (n8n)

Cliente escribe por WhatsApp → n8n lo guarda → Claude prepara un borrador → te llega un correo → tocas **Revisar y decidir**, editas si quieres y eliges **Enviar** o **No enviar** → solo entonces sale el mensaje.

## Cómo entra cada canal

| Canal | Cómo entra | Estado |
|---|---|---|
| WhatsApp | Directo al número del negocio | Listo para conectar |
| Anuncios de Facebook e Instagram | Anuncio "Clic a WhatsApp" | Listo para conectar |
| Mensajes directos de Facebook e Instagram | Respuesta automática de Meta con tu enlace `https://wa.me/TU_NUMERO` | Se configura en Meta |
| TikTok | Tu enlace de WhatsApp en el perfil o el anuncio | Se configura en TikTok |
| Formularios de Facebook, Instagram o TikTok | Te avisa por correo y tú contactas al cliente | Nodos incluidos, desactivados |
| Facebook Marketplace | Manual: invita al cliente a tu WhatsApp | Sin conexión automática |

El cliente tiene que escribir primero. WhatsApp solo permite respuestas libres durante 24 horas desde su último mensaje, y las plantillas de marketing no se entregan a números de EE. UU.

## Conectar

Las claves se pegan solo en **n8n → Credentials**. Nunca en un chat ni en este repositorio, que es público.

1. **n8n:** importa `1-crear-tablas.json` y ejecútalo una vez. Luego importa `2-leads-whatsapp.json`.
2. **Inventario:** en Data tables → `leads_inventario`, agrega cada van con precio publicado y marca `disponible`. No pongas precios mínimos.
3. **Meta:** en developers.facebook.com crea una app de tipo Business con WhatsApp y agrega el número del negocio.
4. **Credenciales en n8n:**
   - Nodo `WhatsApp`: App ID y App Secret.
   - Nodo `Enviar WhatsApp`: token permanente e ID de la cuenta de WhatsApp Business.
   - Nodo `Claude redacta`: clave de API de console.anthropic.com (se paga aparte de la suscripción a Claude).
   - Los tres nodos de correo: tu cuenta de Gmail.
5. **Nodo `Configuración`:** tu correo y el Phone Number ID.
6. **Publica** el flujo. Suscribe además la app a tu cuenta de WhatsApp Business (WABA); n8n no lo hace por ti. Pasos: https://docs.n8n.io/integrations/builtin/trigger-nodes/n8n-nodes-base.whatsapptrigger
7. **Prueba** escribiendo desde otro teléfono antes de poner el número en un anuncio.

## Qué hace por seguridad

- Sin tu "Enviar" no sale nada. Si pasan 23 horas, caduca y te avisa.
- Si el cliente vuelve a escribir, el borrador viejo ya no se puede enviar; te llega otro.
- Si escribe STOP o BAJA, deja de preparar respuestas. START o ALTA lo reactiva.
- Si Claude o WhatsApp fallan, te avisa por correo.
- Quien tenga el enlace del correo puede aprobar ese mensaje: no lo reenvíes.

## Límites

- No escucha audios ni ve fotos: te avisa que llegaron.
- Si un cliente llega sin número visible (nombre de usuario de WhatsApp), te avisa pero no puede responderle.
- Las conversaciones quedan en tu n8n, en la tabla `leads_mensajes`.

Para cambiar el tono o las reglas, edita `construir.js` y ejecuta `node construir.js`.
