import asyncio
from mcp.server import Server
from mcp.server.stdio import stdio_server
import mcp.types as types

server = Server("file-search")

@server.list_tools()
async def list_tools():
    return [types.Tool(
        name="search_file",
        description="Search for text in a file",
        inputSchema={
            "type": "object",
            "properties": {
                "file_path": {"type": "string"},
                "keyword": {"type": "string"}
            },
            "required": ["file_path", "keyword"]
        }
    )]

@server.call_tool()
async def call_tool(name, arguments):
    if name == "search_file":
        file_path = arguments["file_path"]
        keyword = arguments["keyword"]
        
        try:
            with open(file_path, 'r') as f:
                content = f.read()
            
            if keyword in content:
                return [types.TextContent(type="text", text=f"Found '{keyword}' in {file_path}")]
            else:
                return [types.TextContent(type="text", text=f"'{keyword}' not found in {file_path}")]
        except Exception as e:
            return [types.TextContent(type="text", text=f"Error reading file: {str(e)}")]
    
    return [types.TextContent(type="text", text="Unknown tool")]

async def main():
    async with stdio_server() as (read_stream, write_stream):
        await server.run(
            read_stream, 
            write_stream,
            initialization_options={}
        )

if __name__ == "__main__":
    asyncio.run(main())