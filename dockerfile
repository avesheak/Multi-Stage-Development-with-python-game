FROM python:3.11.14-alpine3.23 AS new
WORKDIR /app
COPY game.py .
COPY Art.py .
CMD ["python", "game.py"]