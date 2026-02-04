from taipy import Gui
import taipy.gui.builder as tgb
import mcp_server
import pandas as pd
import asyncio

query = "SELECT * FROM users LIMIT 10;"

async def execute_sql(query: str) -> pd.DataFrame:
    return await pd.DataFrame(mcp_server.execute_sql(query))

async def list_tables() -> pd.DataFrame:
    return await pd.DataFrame(mcp_server.list_tables())

async def get_schema(table: str) -> pd.DataFrame:
    return await pd.DataFrame(mcp_server.get_schema(table))

with tgb.page("home") as page:
    with tgb.part():
        page.text("Welcome to the MCP Server")

    with tgb.layout(columns="1 1 1", gap="10px"):
        page.button("Execute SQL", on_click=execute_sql)
        page.button("List Tables", on_click=list_tables)
        page.button("Get Schema", on_click=get_schema)
    
    with tgb.part():
        page.table("results", data=execute_sql)


if __name__ == "__main__":
    mcp_server.mcp.run(transport="stdio")
    app = Gui(page=page)
    app.run(
        use_reloader=True,
        title="MCP Server",
        port=8080,
        watermark='© 2026 Saif Ur Rehman | All rights reserved.'
    )