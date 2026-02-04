from mcp.server.fastmcp import FastMCP
import psycopg2
import os
from dotenv import load_dotenv
from typing import List, Dict, Any
from decimal import Decimal
from datetime import datetime, date

# Load environment variables from .env file
load_dotenv()

# Initializes your MCP server instance. It's used to register your tools.
mcp = FastMCP("postgres-server")

# Database connection configuration from environment variables
DB_CONFIG = {
    "dbname": os.getenv("DB_NAME", "practice_db"),
    "user": os.getenv("DB_USER", "postgres"),
    "password": os.getenv("DB_PASSWORD", "password123"),
    "host": os.getenv("DB_HOST", "localhost"),
    "port": os.getenv("DB_PORT", "5432"),
}


def convert_value(value: Any) -> Any:
    """Convert PostgreSQL types to JSON-serializable Python types."""
    if isinstance(value, Decimal):
        return float(value)
    elif isinstance(value, (datetime, date)):
        return value.isoformat()
    return value


@mcp.tool()
async def execute_sql(query: str) -> List[Dict]:
    """Execute a SQL query and return the results."""
    sql = query
    with psycopg2.connect(**DB_CONFIG) as conn:
        with conn.cursor() as cur:
            cur.execute(sql)
            columns = [desc[0] for desc in cur.description]
            rows = cur.fetchall()
            # Convert each value to handle Decimal, datetime, etc.
            result = [
                {col: convert_value(val) for col, val in zip(columns, row)}
                for row in rows
            ]
    return result


@mcp.tool()
async def list_tables() -> List[str]:
    """List all tables in the current database."""
    sql = """
        SELECT table_name
        FROM information_schema.tables
        WHERE table_schema = 'public'
    """
    with psycopg2.connect(**DB_CONFIG) as conn:
        with conn.cursor() as cur:
            cur.execute(sql)
            rows = cur.fetchall()

    return [row[0] for row in rows]


@mcp.tool()
async def get_schema(table: str) -> List[Dict]:
    """Return column names and types for a given table."""
    sql = """
        SELECT column_name, data_type
        FROM information_schema.columns
        WHERE table_name = %s
    """
    with psycopg2.connect(**DB_CONFIG) as conn:
        with conn.cursor() as cur:
            cur.execute(sql, (table,))
            rows = [{"column": r[0], "type": r[1]} for r in cur.fetchall()]
    return rows

# Run MCP server using stdio transport for AI assistant integration
if __name__ == "__main__":
    mcp.run(transport="stdio")