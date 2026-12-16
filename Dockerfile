FROM python:3.12-slim
WORKDIR /app
RUN apt-get update && apt-get install -y --no-install-recommends ffmpeg curl unzip ca-certificates && rm -rf /var/lib/apt/lists/*
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
# The public v0.1 release contains the specific licensed model and fixture assets.
RUN curl -fL --retry 2 https://github.com/ngutrum/care-sponsor-ai-fur-good/releases/download/v0.1/Care-Sponsor-Public-Source-v0.1.zip -o /tmp/care.zip \
 && echo '738f0cfc0eb9f83e03c5d2c22878b7024a6452ef8eaf5cbff7f793aff872bf52  /tmp/care.zip' | sha256sum -c - \
 && unzip -q /tmp/care.zip 'care-sponsor/assets/*' 'care-sponsor/public/*' 'care-sponsor/models/nanodet.onnx' -d /tmp/fixture \
 && cp -a /tmp/fixture/care-sponsor/. /app/ && rm -rf /tmp/fixture /tmp/care.zip
COPY . .
RUN useradd -m -u 1000 demo && chown -R demo:demo /app
USER demo
ENV CARE_PUBLIC_DEMO=1 PYTHONUNBUFFERED=1
EXPOSE 7860
CMD ["sh","-c","exec python -m uvicorn app:app --host 0.0.0.0 --port ${PORT:-7860} --workers 1 --limit-concurrency 32 --timeout-keep-alive 5"]
