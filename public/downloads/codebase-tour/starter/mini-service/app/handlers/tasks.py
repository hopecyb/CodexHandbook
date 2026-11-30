from ..responses import response
from ..services.task_service import find_visible_tasks
from ..validation import owner_from_query


def list_tasks(request):
    try:
        owner = owner_from_query(request.query)
    except ValueError as error:
        return response(400, {"error": str(error)})
    return response(200, {"items": find_visible_tasks(owner)})
