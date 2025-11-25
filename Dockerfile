FROM python:3.12-slim

RUN mkdir /Melnychenko
WORKDIR /Melnychenko

COPY translator.py main.py cgi.py ./

RUN pip install --no-cache-dir googletrans==3.1.0a0

CMD ["python", "main.py"]

