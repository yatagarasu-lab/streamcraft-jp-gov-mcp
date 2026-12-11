FROM python:3.12-slim

WORKDIR /app
COPY mcp_proxy.py /app/mcp_proxy.py

RUN useradd --create-home --shell /usr/sbin/nologin mcpuser
USER mcpuser

ENV PYTHONUNBUFFERED=1
ENTRYPOINT ["python3", "/app/mcp_proxy.py"]
