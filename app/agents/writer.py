from ..utils.llm import llm
from app.schemas.models import BusinessDocument, TaskResult

writer_llm = llm.with_structured_output(BusinessDocument)


def generate_document(
    user_request: str,
    task_results: list[TaskResult],
) -> BusinessDocument:

    sections = "\n\n".join(
        f"""
Section:
{result.section}

Content:
{result.content}
"""
        for result in task_results
    )

    prompt = f"""
You are a professional business document writer.

Your responsibility is to transform independently generated document sections into a single polished, coherent business document.

Original User Request:
{user_request}

Generated Sections:
{sections}

Instructions:
- Create a professional and descriptive document title.
- Begin the document with an Executive Summary.
- Organize the content into logical sections with clear headings.
- Merge related sections where appropriate.
- Remove duplicated or redundant information.
- Improve readability, transitions, and logical flow.
- Preserve all important information from the provided sections.
- End the document with a concise Conclusion or Next Steps section.
- You may improve wording and structure for clarity and professionalism.
- Do NOT introduce new project requirements, budgets, timelines, technical details, or factual claims that are not supported by the provided sections.
- If information is missing, do not invent it. Instead, make reasonable editorial adjustments using only the available content.

Return the document in the required structured format.
"""

    return writer_llm.invoke(prompt)