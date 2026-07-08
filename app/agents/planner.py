import json

from ..utils.llm import llm
from ..schemas.models import Plan


def create_plan(user_request: str) -> Plan:
    prompt = f"""
You are an autonomous AI planning agent.

Your ONLY responsibility is to break the user's request into a sequence of executable tasks.

Rules:
- Return between 4 and 8 tasks.
- Tasks should be in execution order.
- The tasks should collectively gather all information required to produce the final business document.
- Only include research tasks when external information is genuinely required.
- Do NOT include generating, formatting, or saving the final document as a task.
- Make reasonable assumptions if information is missing.
- Return ONLY valid JSON.
- Do not include explanations or markdown.

User Request:
{user_request}
"""
    planner_llm = llm.with_structured_output(Plan)

    try:
        return planner_llm.invoke(prompt)

    except Exception:
        return Plan(
            tasks=[
                "Analyze the user's request",
                "Gather required information",
                "Generate the requested document",
                "Review the final output",
            ]
        )