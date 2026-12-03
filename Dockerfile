# syntax=docker/dockerfile:1
FROM python:3.13-alpine
WORKDIR /app
COPY verify.py .
RUN --mount=type=secret,id=render-oidc.aws,target=/var/lib/render/oidc/aws.jwt,required=true \
    --mount=type=secret,id=render-oidc.anthropic,target=/var/lib/render/oidc/anthropic.jwt,required=true \
    --mount=type=secret,id=render-oidc.openai,target=/var/lib/render/oidc/openai.jwt,required=true \
    --mount=type=secret,id=render-oidc.gcp,target=/var/lib/render/oidc/gcp.jwt,required=true \
    --mount=type=secret,id=render-oidc.gcp-credentials.json,target=/var/lib/render/oidc/gcp-credentials.json,required=true \
    python verify.py mounted
RUN python verify.py unmounted
RUN mkdir /www && echo 'OIDC build checks passed' > /www/index.html
CMD ["sh", "-c", "exec python -m http.server ${PORT:-10000} --bind 0.0.0.0 --directory /www"]
