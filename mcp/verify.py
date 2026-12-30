import asyncio
from mcp import ClientSession,StdioServerParameters
from mcp.client.stdio import stdio_client
async def check():
    async with stdio_client(StdioServerParameters(command="/opt/ariana-mcp/launch")) as pipes, ClientSession(*pipes) as session:
        await session.initialize()
        assert len((await session.list_tools()).tools)==15
        for device in ["aiagent","cis1","gateway","l2tp"]:
            result=await session.call_tool("run_diagnostic",{"device":device})
            assert not result.isError
            print(result.content[0].text)
asyncio.run(check())
