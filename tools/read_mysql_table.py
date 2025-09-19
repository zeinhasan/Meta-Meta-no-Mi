
import mysql.connector
from langchain_core.tools import tool

@tool
def read_mysql_table(host, user, password, database, table_name):
    """
    Connects to a MySQL database and reads the contents of a specific table.
    It will attempt to install the 'mysql-connector-python' package if not already installed.
    """
    try:
        # Attempt to connect to the database
        conn = mysql.connector.connect(
            host=host,
            user=user,
            password=password,
            database=database
        )
        cursor = conn.cursor()

        # Query to select all data from the table
        cursor.execute(f"SELECT * FROM {table_name}")

        # Fetch all rows
        rows = cursor.fetchall()

        # Get column names
        column_names = [i[0] for i in cursor.description]

        # Close the connection
        conn.close()

        # Format the output
        if not rows:
            return f"Table '{table_name}' is empty."

        header = " | ".join(column_names)
        data = "\n".join([" | ".join(map(str, row)) for row in rows])

        return f"{header}\n{data}"

    except mysql.connector.Error as err:
        return f"Error: {err}"
