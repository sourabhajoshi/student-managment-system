from django.apps import AppConfig


class StudentsConfig(AppConfig):
    # PK type in db
    default_auto_field = 'django.db.models.BigAutoField'
    
    # app name
    name = 'students'
    
    def ready(self):
        import students.signals
