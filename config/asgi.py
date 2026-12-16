"""
ASGI config for config project.

It exposes the ASGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/4.1/howto/deployment/asgi/
"""

import os
import django
from django.core.asgi import get_asgi_application
from starlette.applications import Starlette
from starlette.routing import Mount, Route

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django_application = get_asgi_application()

from mcpunits.server import mcp
mcp_application = mcp.http_app(path="/")

# application = Starlette(
#     routes=[
#         Route("/mcp", mcp_application),
#         Mount("/", app=django_application),
#     ],
#     lifespan=mcp_application.lifespan,
# )


async def application(scope, receive, send):
    if scope["type"] == "http" and scope["path"].startswith("/mcpunits"):
        await mcp_application(scope, receive, send)
    else:
        await django_application(scope, receive, send)
