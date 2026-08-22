FROM python:3.12-slim AS runtime

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

WORKDIR /app

RUN addgroup --system edgelab && adduser --system --ingroup edgelab edgelab

COPY requirements.lock pyproject.toml ./
COPY backend ./backend
COPY manage.py ./manage.py
COPY README.md ./README.md
RUN pip install --upgrade pip && pip install -r requirements.lock && pip install --no-deps .

USER edgelab

EXPOSE 8000
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
