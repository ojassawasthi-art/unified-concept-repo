"""Read-only MCP access to the bundled employee role catalog."""
from workflow import Contribution, advance
import argparse
import json
import os
from pathlib import Path

from mcp.server.fastmcp import FastMCP
from mcp.types import ToolAnnotations

ROOT = Path(__file__).resolve().parent
CATALOG = {r["id"]: r for r in json.loads((ROOT / "catalog.json").read_text())}
BLOG_ROUTES = json.loads((ROOT / "editorial" / "routes.json").read_text(encoding="utf-8"))
mcp = FastMCP("Role Book", instructions=(
    "For blog and article requests use run_blog and pick a mode from list_blog_workflows. Default to run_team for another business brief unless the user requests a single role. Complete its review loop and give one final answer. "
    "Apply the workflow in the current conversation using available client tools."
), host=os.environ.get("HOST", "127.0.0.1"), port=int(os.environ.get("PORT", 8000)),
    stateless_http=True, json_response=True)
READ = ToolAnnotations(readOnlyHint=True, destructiveHint=False,
                       idempotentHint=True, openWorldHint=False)


@mcp.tool(annotations=READ, structured_output=False)
def list_roles(query: str = "") -> str:
    """List all 34 roles, or filter by terms in their names and descriptions."""
    words = query.casefold().split()
    rows = [role for role in CATALOG.values()
            if all(w in (role["name"] + " " + role["id"] + " " + role["description"]).casefold()
                   for w in words)]
    return json.dumps([{k: r[k] for k in ("id", "name", "description")} for r in rows],
                      ensure_ascii=False)


@mcp.tool(annotations=READ, structured_output=False)
def get_role(role_id: str) -> str:
    """Read one role's complete core workflow and list available field guides."""
    if role_id not in CATALOG:
        raise ValueError("Unknown role ID. Choose an ID returned by list_roles.")
    role = CATALOG[role_id]
    body = (ROOT / "roles" / role_id / "SKILL.md").read_text(encoding="utf-8")
    return body + "\n\nAvailable guides: " + ", ".join(role["guides"])


@mcp.tool(annotations=READ, structured_output=False)
def get_guide(role_id: str, filename: str) -> str:
    """Read a field guide by the exact role ID and filename returned by get_role."""
    if role_id not in CATALOG or filename not in CATALOG[role_id]["guides"]:
        raise ValueError("Unknown guide. Use a filename listed by get_role.")
    return (ROOT / "roles" / role_id / "references" / filename).read_text(encoding="utf-8")


@mcp.tool(annotations=READ, structured_output=False)
def run_team(brief: str, notes: dict[str, Contribution | str] | None = None) -> str:
    """Run all 34 roles on one brief. Start with empty notes, submit reasoned findings with evidence and peer references, then deliver one report covering every role."""
    return json.dumps(advance(brief, notes or {}, CATALOG), ensure_ascii=False)



@mcp.tool(annotations=READ, structured_output=False)
def list_blog_workflows() -> str:
    """List Role Book Editorial tasks with their mode IDs and Role Book owners."""
    return json.dumps([{"mode": mode, "task": row["task"], "owner": row["owner"]}
                       for mode, row in BLOG_ROUTES.items()], ensure_ascii=False)


@mcp.tool(annotations=READ, structured_output=False)
def run_blog(brief: str, mode: str = "write", full_team: bool = True,
             notes: dict[str, Contribution | str] | None = None) -> str:
    """Run a Claude Blog / Codex Blog editorial workflow. Keep mode, brief and full_team stable across calls."""
    if not brief.strip() or mode not in BLOG_ROUTES:
        raise ValueError("Provide a brief and a mode from list_blog_workflows.")
    route = BLOG_ROUTES[mode]
    if full_team:
        result = advance(brief, notes or {}, CATALOG)
    else:
        if notes:
            raise ValueError("Team review notes require full_team=true.")
        result = {"status": "focused_editorial_task", "brief": brief}
    result["editorial"] = {"mode": mode, **route,
        "playbook": "Call get_role with the owner ID for its workflow. Apply the editorial check to the actual input. Record sources and missing evidence. For project files preserve existing frontmatter, links and voice. Use only capabilities available in the client.",
        "delivery": "Return the requested article, audit or other editorial artifact first. Keep team findings and reasons in the same response. Mark unchecked claims and incomplete external checks. Never invent an audit, publication, measurement or source."}
    if result["status"] == "reviewing":
        result["next"] = result["next"].replace("run_team", "run_blog") + " Keep this editorial mode and use its task and check in each handoff."
    elif not full_team:
        result["next"] = "Use the owner playbook and editorial delivery instructions to complete the task."
    return json.dumps(result, ensure_ascii=False)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--transport", choices=["stdio", "http"], default="stdio")
    args = parser.parse_args()
    mcp.run(transport="stdio" if args.transport == "stdio" else "streamable-http")
