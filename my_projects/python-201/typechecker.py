# Practice type hinting

# Create a function using type hints
def greet(greetings: str, name: str) -> str:
    
    return f"{greetings}, {name}! How are you?"


#Call the function using the correct data types
print(greet("Hello", "Allen"))
print(greet("Hello", "32"))
print(greet("95", "Bhris"))
print(greet("True", "4.20"))
