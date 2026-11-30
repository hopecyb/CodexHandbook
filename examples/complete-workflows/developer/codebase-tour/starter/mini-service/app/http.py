from .models import Request


def parse_request(raw):
    if not isinstance(raw, dict) or set(raw) != {"method", "path", "query"}:
        raise ValueError("request fields")
    if not isinstance(raw["method"], str) or not isinstance(raw["path"], str):
        raise ValueError("method and path must be strings")
    query = raw["query"]
    if not isinstance(query, dict) or any(not isinstance(k, str) or not isinstance(v, str) for k, v in query.items()):
        raise ValueError("query must map strings to strings")
    return Request(raw["method"], raw["path"], query)
