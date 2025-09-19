
from langchain_core.tools import tool
import subprocess
import sys

def install_package(package_name: str):
    """Installs a package using pip."""
    subprocess.check_call([sys.executable, "-m", "pip", "install", package_name])

@tool
def list_mysql_tables(host: str, user: str, password: str, database: str) -> list[str]:
    """
    Connects to a MySQL database and lists all table names.
    It will attempt to install the 'mysql-connector-python' package if not already installed.
    """
    try:
        import mysql.connector
    except ImportError:
        print("mysql-connector-python not found. Installing...")
        try:
            install_package("mysql-connector-python")
            import mysql.connector
        except Exception as e:
            return [f"Failed to install mysql-connector-python: {e}"]

    db_connection = None
    try:
        db_connection = mysql.connector.connect(
            host=host,
            user=user,
            password=password,
            database=database
        )
        db_cursor = db_connection.cursor()
        db_cursor.execute("SHOW TABLES")
        tables = [table[0] for table in db_cursor.fetchall()]
        return tables
    except mysql.connector.Error as err:
        return [f"Error: {err}"]
    finally:
        if db_connection and db_connection.is_connected():
            db_connection.close()
