"""Exercise stdio and HTTP using the official MCP client."""
import asyncio
import json
import sys
from pathlib import Path
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from mcp.client.streamable_http import streamable_http_client

ROOT = Path(__file__).resolve().parent
roles = json.loads((ROOT / "catalog.json").read_text())


async def check(streams):
    async with ClientSession(*streams[:2]) as client:
        await client.initialize()
        assert {t.name for t in (await client.list_tools()).tools} == {"list_roles","get_role","get_guide","run_team","list_blog_workflows","run_blog"}
        result = await client.call_tool("list_roles", {})
        assert len(json.loads(result.content[0].text)) == len(roles) == 34
        for role in roles:
            rid = role["id"]
            result = await client.call_tool("get_role", {"role_id":rid})
            assert not result.isError and (ROOT / "roles" / rid / "SKILL.md").read_text() in result.content[0].text
            for guide in role["guides"]:
                result = await client.call_tool("get_guide", {"role_id":rid,"filename":guide})
                assert not result.isError and result.content[0].text == (ROOT/"roles"/rid/"references"/guide).read_text()
        modes = await client.call_tool("list_blog_workflows", {})
        catalog = json.loads(modes.content[0].text)
        assert len(catalog) == 30
        for row in catalog:
            trial = await client.call_tool("run_blog", {"brief":"Test editorial route", "mode":row["mode"], "full_team":False})
            assert not trial.isError and json.loads(trial.content[0].text)["editorial"]["owner"] == row["owner"]
        notes = {}
        for stage_index in range(8):
            reply = await client.call_tool("run_team", {"brief": "Plan a coffee launch", "notes": notes})
            assert not reply.isError
            state = json.loads(reply.content[0].text)
            if stage_index == 7:
                assert state["status"] == "ready_to_synthesize" and state["reviewed"] == 34
                assert len({r["role_id"] for r in state["report_rows"]}) == 34
                assert all(r["finding"] and r["reason"] for r in state["report_rows"])
                break
            assert state["status"] == "reviewing"
            peers = list(notes)[:1]
            for role in state["roles"]:
                assert role["id"] not in notes
                notes[role["id"]] = {"finding": "Fixture for " + role["id"], "reason": "Check handoff coverage",
                                     "basis": "judgment", "evidence": "Synthetic integration test", "builds_on": peers}
        blog = await client.call_tool("run_blog", {"brief":"Plan a coffee launch", "mode":"brief", "notes":notes})
        assert json.loads(blog.content[0].text)["reviewed"] == 34
        first = roles[0]["id"]
        legacy = await client.call_tool("run_team", {"brief":"Test", "notes":{"account-manager":"Earlier draft"}})
        assert json.loads(legacy.content[0].text)["legacy_notes_to_expand"]["account-manager"] == "Earlier draft"
        for overrides in ({"reason":" "}, {"builds_on":["missing-role"]}):
            invalid = {**notes, first: {**notes[first], **overrides}}
            rejected = await client.call_tool("run_team", {"brief":"Test", "notes": invalid})
            assert rejected.isError
        bad = await client.call_tool("get_guide", {"role_id":"lead-hunter","filename":"../LICENSE"})
        assert bad.isError


async def main():
    if len(sys.argv) > 1:
        async with streamable_http_client(sys.argv[1]) as streams:
            await check(streams)
    else:
        async with stdio_client(StdioServerParameters(command=sys.executable,args=[str(ROOT/"server.py")])) as streams:
            await check(streams)
    print("Verified 34 roles and all field guides.")


if __name__ == "__main__":
    asyncio.run(main())
