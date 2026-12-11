import os
import psycopg2
from psycopg2.extras import RealDictCursor

def get_db_connection():
    """
    Creates and returns a connection to the PostgreSQL database.
    I read the connection settings from environment variables and use local defaults
    when they aren't set.
    """
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "localhost"),
        database=os.getenv("DB_NAME", "wiremit"),
        user=os.getenv("DB_USER", "postgres"),
        password=os.getenv("DB_PASSWORD", "password"),
        port=os.getenv("DB_PORT", "5432")
    )

def execute_query(query, params=None, fetch=False, fetch_one=False, commit=False):
    """
    I use this helper to execute SQL queries and handle their results.
    - fetch=True: Returns a list of all results (for SELECT queries returning multiple rows).
    - fetch_one=True: Returns a single dictionary (for SELECT queries expecting one row).
    - commit=True: Saves changes to the database permanently (for INSERT/UPDATE queries).
    """
    # I open a database connection for this query.
    conn = get_db_connection()
    try:
        # I use RealDictCursor so each row is returned as a dictionary.
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            # I pass parameters separately so values aren't interpolated into the SQL.
            cur.execute(query, params)
            
            # I commit changes when the caller requests it.
            if commit:
                conn.commit()
                
            # I return the requested row or rows, if any.
            if fetch_one:
                return cur.fetchone()
            if fetch:
                return cur.fetchall()
        return None
    except Exception as e:
        # I roll back any uncommitted changes if the query fails.
        conn.rollback()
        raise e
    finally:
        # I close the connection when the query is finished.
        conn.close()