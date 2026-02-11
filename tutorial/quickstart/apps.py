# tutorial/quickstart/apps.py

from django.apps import AppConfig

class QuickstartConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    # Altere de 'quickstart' para:
    name = 'tutorial.quickstart'