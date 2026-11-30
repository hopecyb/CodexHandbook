from .handlers.tasks import list_tasks
from .responses import response


def dispatch(request):
    if request.path != "/tasks":
        return response(404, {"error": "not found"})
    if request.method != "GET":
        return response(405, {"error": "method not allowed"})
    return list_tasks(request)
