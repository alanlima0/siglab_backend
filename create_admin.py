import os
import django
from django.contrib.auth import get_user_model

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'setup.settings')
django.setup()

User = get_user_model()

username = os.getenv("DJANGO_ADMIN_USER", "admin")
email = os.getenv("DJANGO_ADMIN_EMAIL", "admin@example.com")
password = os.getenv("DJANGO_ADMIN_PWD", "admin123")

if not User.objects.filter(username=username).exists():
    User.objects.create_superuser(username=username, email=email, password=password)
    print(f"Superuser '{username}' criado com sucesso!")
else:
    print(f"Superuser '{username}' já existe.")
