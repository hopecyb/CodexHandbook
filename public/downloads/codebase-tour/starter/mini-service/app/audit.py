"""Optional formatter; not connected to the current request path."""


def format_event(event):
    return {"event": event, "source": "synthetic"}
