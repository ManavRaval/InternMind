from server.database.excel_db import add_log

def create_log(
    date: str,
    project_name: str,
    detailed_description: str,
    tools_used: str,
    department: str
):
    """
    Create a new internship log entry.
    """
    entry = {
        "date": date,
        "project_name": project_name,
        "detailed_description": detailed_description,
        "tools_used": tools_used,
        "department": department,
    }

    return add_log(entry)