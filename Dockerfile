FROM python:3.14

WORKDIR /app

COPY hello.py /app/

RUN pip install --no-cache-dir flask==3.0.0

EXPOSE 5000

CMD ["python", "hello.py"]
