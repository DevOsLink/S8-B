from modelos.usuario import Usuario
from servicios.canales import CanalNotificacion, EmailCanal, SmsCanal
from servicios.notificacion_service import NotificacionService

Usuario1 = Usuario(nombre="Ana", email="ana@ejemplo.com", telefono="1234567890")

servicion_emal = NotificacionService(EmailCanal())
servicion_emal.enviar_notificacion(Usuario1, "Hola Ana, este es un correo electrónico.")

servicion_sms = NotificacionService(SmsCanal())
servicion_sms.enviar_notificacion(Usuario1, "Hola Ana, este es un mensaje SMS.")