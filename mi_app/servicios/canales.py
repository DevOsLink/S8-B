from abc import ABC, abstractmethod
from mi_app.modelos.usuario import Usuario

class CanalNotificacion(ABC):
    @abstractmethod
    def enviar(self, usuario: Usuario, mensaje: str) -> None:
        pass


class EmailCanal(CanalNotificacion):
    def enviar(self, usuario: Usuario, mensaje: str) -> None:
        print(f"Enviando EMAIL a {usuario.email}: {mensaje}")

class SmsCanal(CanalNotificacion):
    def enviar(self, usuario: Usuario, mensaje: str) -> None:
        print(f"SMS -> {usuario.telefono}: {mensaje}")