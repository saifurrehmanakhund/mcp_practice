from taipy.gui import Gui
import taipy.gui.builder as tgb
import mcp_server
import pandas as pd
import asyncio

# State variables
query = "SELECT * FROM users LIMIT 10;"
table_name = "users"
results = pd.DataFrame({"message": ["Click a button to see results"]})


# Callback handlers (sync functions that bridge to async MCP tools)
def on_execute_sql(state):
    """Execute the SQL query and update results."""
    try:
        data = asyncio.run(mcp_server.execute_sql(state.query))
        if data:
            state.results = pd.DataFrame(data)
        else:
            state.results = pd.DataFrame({"message": ["No results returned"]})
    except Exception as e:
        state.results = pd.DataFrame({"error": [str(e)]})


def on_list_tables(state):
    """List all tables and update results."""
    try:
        tables = asyncio.run(mcp_server.list_tables())
        if tables:
            state.results = pd.DataFrame({"table_name": tables})
        else:
            state.results = pd.DataFrame({"message": ["No tables found"]})
    except Exception as e:
        state.results = pd.DataFrame({"error": [str(e)]})


def on_get_schema(state):
    """Get schema for the specified table and update results."""
    try:
        schema = asyncio.run(mcp_server.get_schema(state.table_name))
        if schema:
            state.results = pd.DataFrame(schema)
        else:
            state.results = pd.DataFrame({"message": ["No schema found"]})
    except Exception as e:
        state.results = pd.DataFrame({"error": [str(e)]})


# Build the UI using Taipy GUI builder
with tgb.Page() as page:
    tgb.text("# MCP Postgres Query Runner", mode="md")
    
    with tgb.layout(columns="1 1", gap="20px"):
        with tgb.part():
            tgb.text("### SQL Query", mode="md")
            tgb.input("{query}", multiline=True, label="Enter SQL Query")
        
        with tgb.part():
            tgb.text("### Table Name (for schema)", mode="md")
            tgb.input("{table_name}", label="Table Name")
    
    with tgb.layout(columns="1 1 1", gap="10px"):
        tgb.button("Execute SQL", on_action=on_execute_sql)
        tgb.button("List Tables", on_action=on_list_tables)
        tgb.button("Get Schema", on_action=on_get_schema)
    
    tgb.text("### Results", mode="md")
    tgb.table("{results}", show_all=True, rebuild=True)


if __name__ == "__main__":
    app = Gui(page=page)
    app.run(
        use_reloader=True,
        title="MCP Postgres Query Runner",
        port=8080,
        watermark="© 2026 Saif Ur Rehman | All rights reserved."
    )