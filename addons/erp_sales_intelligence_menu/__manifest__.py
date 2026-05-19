# -*- coding: utf-8 -*-
{
    "name": "ERP Sales Intelligence — Menu",
    "version": "19.0.1.0.0",
    "category": "Sales",
    "summary": "Mở dashboard Sales Intelligence (web app) trong menu Odoo qua iframe",
    "description": """
        Thêm menu **Sales Intelligence** mở URL nội bộ `/sales_intelligence/embed`
        hiển thị web app Next.js (cấu hình qua System Parameter).

        Sau khi cài: **Cài đặt > Kỹ thuật > Tham số > Tham số hệ thống** và chỉnh
        `erp_sales_intelligence.dashboard_url` trỏ tới URL đầy đủ của apps/web
        (ví dụ `http://your-server:3000`).
    """,
    "author": "ERP Sales Intelligence",
    "license": "LGPL-3",
    "depends": ["base", "web"],
    "data": [
        "data/ir_config_parameter_data.xml",
        "views/menu.xml",
    ],
    "installable": True,
    "application": False,
}
