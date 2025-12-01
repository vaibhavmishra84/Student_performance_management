"""
Database Connection Module
Handles MySQL database connectivity and initialization
"""

import mysql.connector
from mysql.connector import Error
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


class DatabaseConnection:
    """Manages MySQL database connection and initialization"""
    
    def __init__(self, host='localhost', user='root', password='', database='student_management'):
        """
            user (str): Database user
            password (str): Database password
            database (str): Database name
        """
        self.host = host
        self.user = user
        self.password = password
        self.database = database
        self.connection = None
    def connect(self):
        """Connect to MySQL and create database if it doesn't exist"""
        try:
            # Connect to MySQL server first
            self.connection = mysql.connector.connect(
                host=self.host,
                user=self.user,
                password=self.password
            )
            logger.info(f"Connected to MySQL Server at {self.host}")
            self._create_database()
            # Now connect to the specific database
            self.connection.database = self.database
            logger.info(f"Database '{self.database}' is ready to use.")
            return True
        except Error as e:
            logger.error(f"Error while connecting to MySQL: {e}")
            raise

    def _create_database(self):
        """Create database if it doesn't exist (internal use)"""
        try:
            cursor = self.connection.cursor()
            cursor.execute(f"CREATE DATABASE IF NOT EXISTS {self.database}")
            logger.info(f"Database '{self.database}' created or already exists.")
            cursor.close()
        except Error as e:
            logger.error(f"Error creating database: {e}")
            raise

    def select_database(self):
        """Select the student management database"""
        try:
            if self.connection is None:
                raise Error("No connection established")
            self.connection.database = self.database
            logger.info(f"Using database: {self.database}")
        except Error as e:
            logger.error(f"Error selecting database: {e}")
    
    def create_students_table(self):
        """Create students table if it doesn't exist"""
        try:
            if not self.connection or not self.connection.is_connected():
                self.connect()
            
            cursor = self.connection.cursor()
            create_table_query = """
            CREATE TABLE IF NOT EXISTS students (
                name VARCHAR(100) NOT NULL,
                roll_no VARCHAR(20) UNIQUE NOT NULL,
                marks INT NOT NULL,
                grade CHAR(1) NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
            )
            """
            cursor.execute(create_table_query)
            self.connection.commit()
            logger.info("Students table ready")
        except Error as e:
            logger.error(f"Error creating students table: {e}")
    
    def get_connection(self):
        """Get current database connection"""
        return self.connection
    
    def disconnect(self):
        """Close database connection"""
        try:
            if self.connection and self.connection.is_connected():
                self.connection.close()
                logger.info("MySQL connection closed")
        except Error as e:
            logger.error(f"Error closing connection: {e}")
    
    def execute_query(self, query, params=None, fetch=False):
        """
        Execute a database query
        
        Args:
            query (str): The SQL query to execute.
            params (tuple, optional): Query parameters. Defaults to None.
            fetch (bool, optional): Whether to fetch results. Defaults to False.
            
        Returns:
            list or None: Query results if fetch=True, None otherwise
        """
        try:
            if not self.connection or not self.connection.is_connected():
                self.connect()

            cursor = self.connection.cursor(dictionary=True)
            cursor.execute(query, params or ())
            
            if fetch:
                result = cursor.fetchall()
                cursor.close()
                return result
            else:
                self.connection.commit()
                cursor.close()
                return None
        except Error as e:
            logger.error(f"Error executing query: {e}")
            raise
