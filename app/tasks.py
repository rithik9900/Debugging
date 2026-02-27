from crewai import Task

def create_tasks(agents):
    analyst = agents[0]

    task = Task(
        description="""
You are a financial analyst.

Extract the following:
1. Total Revenue
2. Net Profit
3. Key Risks
4. Financial Health Score (1-10)

Return strictly in JSON format:
{
    "revenue": "",
    "net_profit": "",
    "risks": [],
    "health_score": ""
}
""",
        expected_output="""
A JSON object containing:
- revenue (string)
- net_profit (string)
- risks (list of strings)
- health_score (number 1-10)
""",
        agent=analyst
    )

    return [task]