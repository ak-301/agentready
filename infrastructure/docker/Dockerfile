FROM python:3.12-slim
WORKDIR /app
COPY pyproject.toml README.md ENGINEERING.md ./
COPY services ./services
COPY integrations ./integrations
COPY apps ./apps
COPY packages ./packages
RUN pip install --no-cache-dir -e ".[dev]"
EXPOSE 8000 8080 8090
CMD ["agentready-gateway"]
