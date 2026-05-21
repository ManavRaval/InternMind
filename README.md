# internMind 🧠

An AI-powered work journal built on the **Model Context Protocol (MCP)**.
Log, retrieve, and reflect on your daily work — all through a natural conversation with Claude.

---

## What it does

Instead of manually filling spreadsheets or writing end-of-day notes,
you just tell Claude what you worked on. internMind handles the logging.

**Example:**
> "Log that today I worked on the OQ_Bot pipeline using Python and OpenAI API
>  for the automation team"

Claude calls the MCP tool, structures the entry, and writes it to your log.
You can also ask Claude to summarise your week, filter by project, or recall
what tools you used on a specific date — all in plain English.

---

## Architecture

```
Claude Desktop (MCP Client)
        │
        │  stdio transport
        ▼
  main.py  ──  FastMCP server  ──  tools/
                                    ├── read_tools.py
                                    └── write_tools.py
                                           │
                                    database/
                                    └── excel_db.py
                                           │
                                    data/internship_log.xlsx
```

---

## Tech Stack

| Layer | Technology |
|---|---|
| MCP Framework | [FastMCP](https://github.com/jlowin/fastmcp) |
| AI Client | Claude Desktop |
| Transport | stdio |
| Data store | Excel (openpyxl + pandas) |
| Language | Python 3.11+ |

---

## Project Structure

```
internMind/
├── data/
│   └── internship_log.xlsx     # your local log file (gitignored)
├── server/
│   ├── database/
│   │   └── excel_db.py         # Excel read/write layer
│   └── tools/
│       ├── read_tools.py       # MCP read tool
│       └── write_tools.py      # MCP write tool
├── main.py                     # MCP server entry point
├── requirements.txt
└── README.md
```

---

## Getting Started

### 1. Clone the repo
```bash
git clone https://github.com/ManavRaval/internMind.git
cd internMind
```

### 2. Create a virtual environment
```bash
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Claude Desktop

Add this to your `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "internMind": {
      "command": "python",
      "args": ["path/to/internMind/main.py"]
    }
  }
}
```

### 5. Run
Restart Claude Desktop — internMind will appear as a connected MCP server.

---

## MCP Tools

| Tool | Description |
|---|---|
| `read_all_logs_tool` | Fetches all work log entries |
| `create_log_tool` | Creates a new structured log entry |

---

## Roadmap

- [ ] Migrate backend from Excel → PostgreSQL (Supabase)
- [ ] Add weekly summary tool
- [ ] Filter logs by project / date range
- [ ] Public deployment with auth

---

## Author

**Manav** — CS Engineer, PDEU 2025  
[LinkedIn](https://linkedin.com/in/manavraval2004) · [GitHub](https://github.com/ManavRaval)
**Claude!** — AI helper.  
