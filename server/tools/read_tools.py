from server.database.excel_db import get_all_logs

def read_all_logs():
    """
    Fetch all internship logs.
    """
    return get_all_logs()