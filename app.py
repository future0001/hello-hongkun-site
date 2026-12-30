import os

from flask import Flask, Response, stream_with_context

app = Flask(__name__)


@app.route("/")
def home():
    return """<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><title>Hello from Helsinki</title><style>body{font-family:system-ui,sans-serif;margin:3rem;line-height:1.6;color:#17324f}h1{color:#0b5cad}.card{border:1px solid #d7e3f0;border-radius:12px;padding:1.5rem;max-width:640px}</style></head><body><div class="card"><h1>Hello from Helsinki!</h1><p>这是一个部署在 NameOcean 赫尔辛基免费服务器上的真实小网站。</p><p>部署时间：2026-12-30。它不是平台默认欢迎页。</p><p><a href="/health">健康检查</a></p></div></body></html>"""


@app.route("/health")
def health():
    return {"ok": True, "service": "hello-hongkun-site", "region": "Helsinki"}


@app.route("/speed")
def speed():
    total = 50 * 1024 * 1024

    def gen():
        remaining = total
        while remaining > 0:
            chunk = os.urandom(min(65536, remaining))
            remaining -= len(chunk)
            yield chunk

    return Response(
        stream_with_context(gen()),
        content_type="application/octet-stream",
        headers={"Content-Length": str(total), "Cache-Control": "no-cache"},
    )
