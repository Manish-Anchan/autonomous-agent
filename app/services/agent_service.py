from ..agents.executor import execute_plan
from ..agents.planner import create_plan
from ..agents.writer import generate_document
from ..services.docx_generator import generate_docx


def run_agent(user_request: str) -> dict:

    plan = create_plan(user_request)

    results = execute_plan(
        user_request,
        plan.tasks,
    )

    document = generate_document(
        user_request,
        results,
    )

    document_path = generate_docx(document)

    return {
        "status": "success",
        "execution_plan": plan.tasks,
        "document_path": document_path,
    }