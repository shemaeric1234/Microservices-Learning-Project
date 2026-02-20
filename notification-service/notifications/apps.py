from django.apps import AppConfig
import threading


class NotificationsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'notifications'

    def ready(self):
        from .consumer import start_consumer

        thread = threading.Thread(target=start_consumer)
        thread.daemon = True
        thread.start()

        print("Notification consumer thread started.")
