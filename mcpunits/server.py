# mcp_app/server.py
from asgiref.sync import sync_to_async
from django.contrib.auth import get_user_model
from django.db import close_old_connections
from fastmcp import FastMCP
from units.models import Units


User = get_user_model()
mcp = FastMCP(name="UMIS MCP Server")


def _fetchunit(unit: str) -> str:
    close_old_connections()
    try:
        unit = Units.objects.get(name=unit)
        return unit.code or "No code set"
    except User.DoesNotExist:
        return "Unit not found"
    finally:
        close_old_connections()


@mcp.tool()
async def getunit(unit: str) -> str:
    """Retrieve the email address for a given Django username."""
    return await sync_to_async(_fetchunit)(unit)
