# -*- coding: utf-8 -*-
from urllib.parse import urlparse

from markupsafe import escape
from odoo import http
from odoo.http import request


def _safe_dashboard_url(raw: str) -> str:
    """Chỉ cho phép http/https và có host, tránh javascript: / dữ liệu rác."""
    raw = (raw or "").strip()
    if not raw:
        return "http://127.0.0.1:3000"
    parsed = urlparse(raw)
    if parsed.scheme not in ("http", "https") or not parsed.netloc:
        return "http://127.0.0.1:3000"
    return raw


class SalesIntelligenceController(http.Controller):
    @http.route("/sales_intelligence/embed", type="http", auth="user", website=False)
    def embed(self, **_kwargs):
        """Trang full-viewport iframe — mở từ menu Odoo (act_url target=self)."""
        raw = (
            request.env["ir.config_parameter"]
            .sudo()
            .get_param("erp_sales_intelligence.dashboard_url", "http://127.0.0.1:3000")
        )
        url = _safe_dashboard_url(raw)
        safe = escape(url)
        html = f"""<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="utf-8"/>
  <meta name="viewport" content="width=device-width, initial-scale=1"/>
  <title>Sales Intelligence</title>
  <style>
    html, body {{ margin: 0; height: 100%; overflow: hidden; background: #f8f9fa; }}
    iframe {{ width: 100%; height: 100%; border: 0; display: block; }}
  </style>
</head>
<body>
  <iframe src="{safe}" title="Sales Intelligence"></iframe>
</body>
</html>"""
        return request.make_response(html, headers=[("Content-Type", "text/html; charset=utf-8")])
