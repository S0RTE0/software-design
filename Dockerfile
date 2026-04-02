FROM python:3.14.3-slim

WORKDIR /task

COPY . /task

CMD ["python", "main.py"]
