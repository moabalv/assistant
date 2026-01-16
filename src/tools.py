from langchain.tools import tool

@tool
def calculator(operation: str, a: float, b: float) -> float:
    """
    Calcula operações matemáticas básicas.
    operation: add | subtract | multiply | divide | power
    """
    if operation == "add":
        return a + b
    elif operation == "subtract":
        return a - b
    elif operation == "multiply":
        return a * b
    elif operation == "divide":
        if b == 0:
            raise ValueError("Divisão por zero")
        return a / b
    elif operation == "power":
        return a ** b
    else:
        raise ValueError("Operação inválida")