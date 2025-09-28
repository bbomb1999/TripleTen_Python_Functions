def square(x):
    result = x * x

    return result

squared_num = square(10)
print(squared_num)

assert squared_num == 100


# A login function with two parameters
def login(username, password):
    # True if the username is "user" and the password is "pass", otherwise False
    if username == "user" and password == "pass":
        return True
    else:
        return False

# Verify the test of the login function
assert login("user", "pass") == True, "Login should succeed with correct credentials"