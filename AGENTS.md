# AGENTS.md (Cursor)

## Project overview

This repo is a small demo app:

- **Backend tools**: an **MCP server** exposing Postgres utilities as tools:
  - `execute_sql(query: str) -> List[Dict]`
  - `list_tables() -> List[str]`
  - `get_schema(table: str) -> List[Dict]`
- **Frontend**: a **single-page Taipy** web UI that triggers those tools and renders returned data in a table.

The goal is a simple “query runner” web page: click a button (or submit a query), run the MCP tool, and show results in a Taipy table.

---

## Repository structure

- `main.py`
  - Taipy app entrypoint.
  - Defines UI (page layout) and handlers that call MCP tools and populate `results` shown in a table.
- `mcp_server.py`
  - MCP server definition using `FastMCP`.
  - Implements Postgres calls using `psycopg2` and env vars.
- `pyproject.toml`, `poetry.lock`, `poetry.toml`
  - Poetry-managed dependencies and configuration.

---

## Key concepts / mental model

### MCP server (`mcp_server.py`)
- Uses `FastMCP("postgres-server")` and registers tools via `@mcp.tool()`.
- Each tool opens a Postgres connection, executes a query, returns plain Python data:
  - `execute_sql` returns `List[Dict]` (rows keyed by column names).
  - `list_tables` returns `List[str]` (table names).
  - `get_schema` returns `List[Dict]` with `{column, type}`.

### Taipy app (`main.py`)
- Single page (`home`) built with `taipy.gui.builder`.
- Must maintain Taipy state variables:
  - `query`: the SQL string to run
  - `results`: a pandas DataFrame (or list of dicts) shown in the table
- Button clicks call handler functions which should:
  1. call a tool (`execute_sql`, `list_tables`, `get_schema`)
  2. convert returned python objects into a DataFrame
  3. store that DataFrame in the `results` state so the UI updates

**Important**: Taipy callbacks are usually easiest as **sync functions**. If async is needed, it should be bridged cleanly (e.g., `asyncio.run(...)` or Taipy-supported async patterns). Avoid mixing `await` with non-async UI callbacks.

---

## Environment configuration

The MCP tools read Postgres config from environment variables (optionally via `.env`):

- `DB_NAME` (default: `practice_db`)
- `DB_USER` (default: `postgres`)
- `DB_PASSWORD` (default: `password123`)
- `DB_HOST` (default: `localhost`)
- `DB_PORT` (default: `5432`)
