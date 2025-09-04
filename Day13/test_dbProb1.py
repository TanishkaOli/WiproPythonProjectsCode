"""
Name    : Tanishka Oli  
ID      : 31254  
Date    : 21.07.25  
Purpose : Simulate a database connection setup and teardown using setup_module and teardown_module functions. 
          Validate the database connection within a test case.
"""

# --------- Setup method to simulate DB connection ---------
def setup_module():
    global dbConnection
    print("\n[Setup] Setting up DB connection")
    dbConnection = "TestDBConnection"

# --------- Teardown method to close DB connection ---------
def teardown_module():
    global dbConnection
    print("\n[Teardown] Closing DB connection")
    dbConnection = None

# --------- Test case ---------
def test_db_connection_is_not_none():
    print(f"[Test] DB Connection: {dbConnection}")
    assert dbConnection is not None
