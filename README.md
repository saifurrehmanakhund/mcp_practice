# MCP Postgres Query Runner

A web application that combines a **Model Context Protocol (MCP) server** with a **Taipy web UI** to provide an interactive SQL query runner for PostgreSQL databases.

## Features

- **Execute SQL Queries**: Run arbitrary SQL queries against your PostgreSQL database
- **List Tables**: View all tables in the database
- **Get Schema**: Inspect column names and data types for any table
- **Real-time Results**: Results are displayed in an interactive, sortable table

## Architecture

```
┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐
│   Taipy Web UI  │────▶│   MCP Server    │────▶│   PostgreSQL    │
│   (main.py)     │     │ (mcp_server.py) │     │    Database     │
└─────────────────┘     └─────────────────┘     └─────────────────┘
```

- **`main.py`**: Taipy GUI application with input fields, buttons, and results table
- **`mcp_server.py`**: MCP server exposing PostgreSQL tools (`execute_sql`, `list_tables`, `get_schema`)

## Prerequisites

- Python 3.12
- PostgreSQL database
- Poetry (for dependency management)

## Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd mcp_practice
   ```

2. **Install dependencies**
   ```bash
   poetry install
   ```

3. **Configure environment variables**
   
   Create a `.env` file in the project root:
   ```env
   DB_NAME=practice_db
   DB_USER=postgres
   DB_PASSWORD=your_password
   DB_HOST=localhost
   DB_PORT=5432
   ```

## Usage

### Run the Web Application

```bash
poetry run python main.py
```

The application will start at `http://127.0.0.1:8080`

### Run the MCP Server (for AI Assistant Integration)

```bash
poetry run python mcp_server.py
```

This runs the MCP server with stdio transport for integration with AI assistants like Claude.

### Test with MCP Inspector

```bash
npx @modelcontextprotocol/inspector poetry run python mcp_server.py
```

## MCP Tools

The server exposes three tools:

| Tool | Description | Parameters |
|------|-------------|------------|
| `execute_sql` | Execute any SQL query | `query: str` |
| `list_tables` | List all tables in the database | None |
| `get_schema` | Get column names and types for a table | `table: str` |

## Database Schema

The `yaml_files/` folder contains YAML definitions for the database tables:

- **users**: User information (user_id, signup_date, country, device_type)
- **subscriptions**: Subscription plans and status
- **sessions**: User session tracking
- **payments**: Payment transactions (payment_id, amount_usd, method, payment_date)

### Example Queries

**Monthly Revenue by Payment Method**
```sql
SELECT
  DATE_TRUNC('month', p.payment_date) AS month,
  p.method AS payment_method,
  SUM(p.amount_usd) AS revenue_usd
FROM payments p
GROUP BY 1, 2
ORDER BY 1, 2;
```

**Revenue by Subscription Plan**
```sql
SELECT
  s.plan,
  SUM(p.amount_usd) AS revenue_usd
FROM payments p
JOIN subscriptions s ON p.subscription_id = s.subscription_id
GROUP BY 1
ORDER BY revenue_usd DESC;
```

## Project Structure

```
mcp_practice/
├── main.py           # Taipy web application
├── mcp_server.py     # MCP server with PostgreSQL tools
├── pyproject.toml    # Poetry dependencies
├── poetry.lock       # Locked dependencies
├── .env              # Environment variables (not in git)
├── .gitignore        # Git ignore rules
├── AGENTS.md         # AI agent instructions
├── README.md         # This file
└── yaml_files/       # Database schema definitions
    ├── payments.yaml
    ├── sessions.yaml
    ├── subscription.yaml
    └── users.yaml
```

## Dependencies

| Package | Version | Description |
|---------|---------|-------------|
| taipy | ^4.1.0 | Web UI framework |
| mcp | ^1.26.0 | Model Context Protocol SDK |
| psycopg2-binary | ^2.9.11 | PostgreSQL adapter |
| pandas | 2.2.2 | Data manipulation |
| python-dotenv | ^1.0.0 | Environment variable loading |

## License

All rights reserved. © 2026 Saif Ur Rehman

## Author

**Saif Ur Rehman**  
Email: saifurrehmanakhund@gmail.com
