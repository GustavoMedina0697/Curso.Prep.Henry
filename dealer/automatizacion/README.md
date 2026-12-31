# Leads a WhatsApp con tu autorización (n8n)

Cliente escribe por WhatsApp → n8n lo guarda → Claude prepara un borrador → te llega a Telegram → tocas **Enviar**, **Editar** o **No enviar** → solo entonces sale el mensaje.

## Cómo entra cada canal

| Canal | Cómo entra | Estado |
|---|---|---|
| WhatsApp | Directo al número del negocio | Listo para conectar |
| Anuncios de Facebook e Instagram | Anuncio "Clic a WhatsApp" | Listo para conectar |
| Mensajes directos de Facebook e Instagram | Respuesta automática de Meta con tu enlace `https://wa.me/TU_NUMERO` | Se configura en Meta |
| TikTok | Tu enlace de WhatsApp en el perfil o el anuncio | Se configura en TikTok |
| Formularios de Facebook, Instagram o TikTok | Te avisa por Telegram y tú contactas al cliente | Nodos incluidos, desactivados |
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
   - Nodos de Telegram: el token de tu bot, creado con @BotFather. Escríbele primero al bot.
   - Nodo `Respaldo por correo`: tu cuenta de Gmail. Solo se usa si Telegram falla.
5. **Nodo `Configuración`:** tu correo, tu número de chat de Telegram y el Phone Number ID. Pon el mismo número de Telegram en `Botón de Telegram` → User IDs, para que solo tú puedas aprobar.
6. **Publica** el flujo. Si lo cambias después, apágalo y vuelve a publicarlo; si solo lo republicas, Meta puede dejar de mandar mensajes. Suscribe además la app a tu cuenta de WhatsApp Business (WABA); n8n no lo hace por ti. Pasos: https://docs.n8n.io/integrations/builtin/trigger-nodes/n8n-nodes-base.whatsapptrigger
7. **Prueba** escribiendo desde otro teléfono antes de poner el número en un anuncio.

## Qué hace por seguridad

- Sin tu "Enviar" no sale nada. Si pasan 23 horas, caduca y te avisa.
- Si el cliente vuelve a escribir, el borrador viejo ya no se puede enviar; te llega otro.
- Si escribe STOP o BAJA, deja de preparar respuestas. START o ALTA lo reactiva.
- Si Claude o WhatsApp fallan, te avisa por Telegram.
- Los botones solo funcionan con tu usuario de Telegram. Quien tenga el enlace de **Editar** puede aprobar ese mensaje: no lo reenvíes.

## Límites

- No escucha audios ni ve fotos: te avisa que llegaron.
- Si un cliente llega sin número visible (nombre de usuario de WhatsApp), te avisa pero no puede responderle.
- Las conversaciones quedan en tu n8n, en la tabla `leads_mensajes`.

Para cambiar el tono o las reglas, edita `construir.js` y ejecuta `node construir.js`.

## Con tu número de siempre (Telnyx)
`3-leads-telnyx.json` es el mismo flujo, pero recibe y envía por Telnyx, para que el número siga también en la app WhatsApp Business (coexistencia).

- Si contestas desde la app, no se manda un borrador encima.
- Comprueba la firma de Telnyx antes de leer un aviso.
- Si WhatsApp no entrega un mensaje, te avisa por Telegram.
- Hay que llenar cada `PON_AQUI_...` y crear en n8n una credencial **Bearer Auth** con la API key de Telnyx para **Enviar WhatsApp**.
- No lo publiques a la vez que `2-leads-whatsapp.json`: un bot de Telegram solo puede avisar a un flujo.
