FROM python:3.13-slim

WORKDIR /app

ENV PYTHONIOENCODING=utf-8

COPY sick_leave/ ./sick_leave/
COPY main.py ./

CMD ["python", "main.py"]