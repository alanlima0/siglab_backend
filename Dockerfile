FROM python:3.12

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

# Script para criar superuser automático
COPY create_admin.py .

CMD ["sh", "-c", "python manage.py migrate && python create_admin.py && python manage.py runserver 0.0.0.0:8001"]
