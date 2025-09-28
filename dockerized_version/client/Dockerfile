# Client Dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY app/ /app/
# default server name matches compose service "server"
ENV HOST=server
ENV PORT=12345
CMD ["python","/app/udp_client.py"]