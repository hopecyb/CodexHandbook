"""Retired demonstration handler; router does not import this module."""


def handle_request(request):
    return {"status": 200, "body": {"items": [], "legacy": True}}
