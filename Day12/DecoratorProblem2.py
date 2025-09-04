# Decorator for admin-only access
def requireAdmin(func):
    def wrapper(user, *args, **kwargs):
        if user.get("role") == "admin":
            return func(user, *args, **kwargs)
        else:
            print(f"Access Denied for user: {user.get('username')}")
    return wrapper

# Protected function
@requireAdmin
def deleteUser(user, userId):
    print(f"User {userId} deleted by {user['username']}")

# Test cases
if __name__ == "__main__":
    adminUser = {'username': 'Ashutosh', 'role': 'admin'}
    normalUser = {'username': 'Arshia Mathur', 'role': 'user'}

    deleteUser(adminUser, 100)    
    deleteUser(normalUser, 200)  
