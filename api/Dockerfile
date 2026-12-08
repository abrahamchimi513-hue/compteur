FROM python:3.12-alpine
RUN adduser -D -u 10001 appuser && mkdir /data && chown appuser /data
WORKDIR /app
COPY app.py .
USER appuser
EXPOSE 5000
HEALTHCHECK --interval=10s --timeout=3s --start-period=5s --retries=3 CMD wget -qO- http://127.0.0.1:5000/health || exit 1
CMD ["python", "app.py"]
