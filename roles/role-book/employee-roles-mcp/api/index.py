"""Request-scoped Streamable HTTP for serverless workers, including cold starts."""
from server import FastMCP, READ, get_guide, get_role, list_roles, mcp, run_team, list_blog_workflows, run_blog


async def app(scope, receive, send):
    if scope["type"] == "lifespan":
        while True:
            event = await receive()
            if event["type"] == "lifespan.startup":
                await send({"type": "lifespan.startup.complete"})
            elif event["type"] == "lifespan.shutdown":
                await send({"type": "lifespan.shutdown.complete"})
                return
    if scope.get("path") == "/api/index":
        scope = dict(scope, path="/mcp", raw_path=b"/mcp")
    server = FastMCP("Role Book", host="0.0.0.0",
                     instructions=mcp.instructions, stateless_http=True, json_response=True)
    for tool in (list_roles, get_role, get_guide, run_team, list_blog_workflows, run_blog):
        server.add_tool(tool, annotations=READ, structured_output=False)
    http = server.streamable_http_app()
    async with server.session_manager.run():
        await http(scope, receive, send)
