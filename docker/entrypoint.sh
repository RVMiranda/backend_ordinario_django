#!/bin/sh

echo "🟦 Iniciando entrypoint del backend Django..."



# Levantar servidor
echo "🟪 Levantando servidor Django en 0.0.0.0:8000..."
python manage.py runserver 0.0.0.0:8000