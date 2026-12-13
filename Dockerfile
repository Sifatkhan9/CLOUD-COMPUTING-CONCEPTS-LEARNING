FROM python:3.12-slim

WORKDIR /app

COPY app.py .

ENV APP_ENV=production
ENV PORT=8080

EXPOSE 8080

CMD ["python", "app.py"]
