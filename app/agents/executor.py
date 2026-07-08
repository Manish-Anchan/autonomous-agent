from ..utils.llm import llm
from ..schemas.models import TaskResult
from ..utils.tools import should_search, search_web


SYSTEM_PROMPT = """
You are an autonomous AI execution agent.

Your responsibility is to complete ONE task.

Your output will become one section of a professional business document.

Rules:
- Complete only the current task.
- If external information is provided, use it naturally.
- Keep the response concise (150-250 words).
- Use bullet points where appropriate.
- Do NOT generate the complete document.
"""


def execute_plan(
    user_request: str,
    tasks: list[str],
) -> list[TaskResult]:

    results = []

    for task in tasks:

        external_information = ""

        if should_search(task):
            external_information = search_web(task)

        prompt = f"""
Original Request:
{user_request}

Current Task:
{task}

External Information:
{external_information if external_information else "None"}
"""

        response = llm.invoke(
            SYSTEM_PROMPT + "\n\n" + prompt
        )

        results.append(
            TaskResult(
                section=task,
                content=response.content.strip(),
            )
        )

    return results