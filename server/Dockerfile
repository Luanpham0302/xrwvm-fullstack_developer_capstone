FROM node:22-slim AS frontend-build

WORKDIR /frontend

COPY frontend/package*.json ./
RUN npm install

COPY frontend/ .
RUN npm run build

FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt whitenoise

COPY . .

COPY --from=frontend-build /frontend/build /app/frontend/build

ENV PYTHONUNBUFFERED=1

ENV DJANGO_SETTINGS_MODULE=djangoproj.deployment_settings

RUN python manage.py collectstatic --noinput

EXPOSE 8000

CMD ["sh", "-c", "python manage.py migrate && python manage.py loaddata cars && gunicorn djangoproj.wsgi:application --bind 0.0.0.0:8000 --workers 1"]
