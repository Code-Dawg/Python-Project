
def access(func):
    def wrapper(name):
        if name == "darshan":
            return func(name)
        else:
            print(f"{name} you cannt logged")
        return wrapper

@access
def login(name):
    return (f"{name} you are logged")

login("darshan")
    
