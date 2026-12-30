FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY workflow.py server.py catalog.json LICENSE ./
COPY editorial ./editorial
COPY roles ./roles
USER 65534:65534
ENV HOST=0.0.0.0 PORT=8000
EXPOSE 8000
CMD ["python", "server.py", "--transport", "http"]
