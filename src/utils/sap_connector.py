"""
SAP Database Connection Handler
Supports connecting to SAP databases via ODBC or direct connection
"""

import pyodbc
from typing import Optional, List, Dict, Any


class SAPConnector:
    """Handles SAP database connections and queries"""

    def __init__(self):
        self.connection: Optional[pyodbc.Connection] = None
        self.is_connected = False

    def connect_odbc(self, dsn: str, username: str, password: str) -> bool:
        """
        Connect to SAP via ODBC DSN
        
        Args:
            dsn: ODBC Data Source Name
            username: Database username
            password: Database password
            
        Returns:
            True if connection successful, False otherwise
        """
        try:
            self.connection = pyodbc.connect(
                f"DSN={dsn};UID={username};PWD={password}"
            )
            self.is_connected = True
            return True
        except pyodbc.Error as e:
            print(f"ODBC Connection Error: {e}")
            self.is_connected = False
            return False

    def connect_direct(self, server: str, port: int, database: str, 
                      username: str, password: str) -> bool:
        """
        Connect to SAP database directly
        
        Args:
            server: Server hostname/IP
            port: Database port
            database: Database name
            username: Database username
            password: Database password
            
        Returns:
            True if connection successful, False otherwise
        """
        try:
            connection_string = (
                f"Driver={{ODBC Driver 17 for SQL Server}};"
                f"Server={server},{port};"
                f"Database={database};"
                f"UID={username};"
                f"PWD={password};"
            )
            self.connection = pyodbc.connect(connection_string)
            self.is_connected = True
            return True
        except pyodbc.Error as e:
            print(f"Direct Connection Error: {e}")
            self.is_connected = False
            return False

    def disconnect(self) -> bool:
        """
        Disconnect from database
        
        Returns:
            True if disconnection successful
        """
        if self.connection:
            try:
                self.connection.close()
                self.is_connected = False
                return True
            except pyodbc.Error as e:
                print(f"Disconnection Error: {e}")
                return False
        return True

    def execute_query(self, query: str) -> List[Dict[str, Any]]:
        """
        Execute a SELECT query and return results
        
        Args:
            query: SQL query to execute
            
        Returns:
            List of dictionaries containing query results
        """
        if not self.is_connected or self.connection is None:
            raise ConnectionError("Not connected to database")

        try:
            cursor = self.connection.cursor()
            cursor.execute(query)
            
            # Get column names
            columns = [description[0] for description in cursor.description]
            
            # Fetch all results as dictionaries
            results = []
            for row in cursor.fetchall():
                results.append(dict(zip(columns, row)))
            
            cursor.close()
            return results
        except pyodbc.Error as e:
            print(f"Query Execution Error: {e}")
            return []

    def get_tables(self) -> List[str]:
        """
        Get list of available tables in connected database
        
        Returns:
            List of table names
        """
        if not self.is_connected or self.connection is None:
            raise ConnectionError("Not connected to database")

        try:
            cursor = self.connection.cursor()
            tables = []
            for row in cursor.tables():
                if row.table_type == 'TABLE':
                    tables.append(row.table_name)
            cursor.close()
            return tables
        except pyodbc.Error as e:
            print(f"Get Tables Error: {e}")
            return []

    def get_table_columns(self, table_name: str) -> List[str]:
        """
        Get column names for a specific table
        
        Args:
            table_name: Name of the table
            
        Returns:
            List of column names
        """
        if not self.is_connected or self.connection is None:
            raise ConnectionError("Not connected to database")

        try:
            cursor = self.connection.cursor()
            cursor.execute(f"SELECT * FROM {table_name} WHERE 1=0")
            columns = [description[0] for description in cursor.description]
            cursor.close()
            return columns
        except pyodbc.Error as e:
            print(f"Get Columns Error: {e}")
            return []

    def import_table(self, table_name: str, limit: Optional[int] = None) -> List[Dict[str, Any]]:
        """
        Import entire table or limited rows
        
        Args:
            table_name: Name of table to import
            limit: Optional row limit
            
        Returns:
            List of dictionaries containing table data
        """
        if not self.is_connected:
            raise ConnectionError("Not connected to database")

        try:
            query = f"SELECT * FROM {table_name}"
            if limit:
                query += f" LIMIT {limit}"
            return self.execute_query(query)
        except Exception as e:
            print(f"Import Table Error: {e}")
            return []
