FROM node:22-slim AS ui
WORKDIR /ui
COPY frontend/package*.json ./
RUN npm ci
COPY frontend/ .
RUN npm run build

FROM python:3.12-slim AS base
WORKDIR /app
ENV OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
COPY backend/requirements-lock.txt .
RUN pip install --no-cache-dir -r requirements-lock.txt

FROM base AS model
COPY ml/ ./ml/
RUN python -m ml.compact

FROM base
COPY backend/ backend/
COPY dataset/survey_profile_options.json dataset/
COPY ml/*.py ml/
COPY ml/evaluation/survey2024/metrics.json ml/evaluation/survey2024/
COPY --from=model /app/compact.joblib /app/compact.joblib
COPY --from=ui /ui/dist/ dist/
COPY scripts/render-start.sh scripts/
ENV ML_MODEL_PATH=/app/compact.joblib DJANGO_SETTINGS_MODULE=config.container
USER 10001
EXPOSE 8000
CMD ["bash", "scripts/render-start.sh"]
