from tools.calculator_tool import calculator
from tools.reverser_tool import reverse_text

def run_agent(query: str):

    query_lower = query.lower()

    if "calculate" in query_lower:

        expression = query_lower.replace("calculate", "").strip()

        return calculator.invoke(expression)

    elif "reverse" in query_lower:

        text = query.replace("reverse", "").strip()

        return reverse_text.invoke(text)

    else:

        return "No suitable tool found."