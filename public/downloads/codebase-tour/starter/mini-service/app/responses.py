def response(status, body):
    return {"status": status, "headers": {"content-type": "application/json"}, "body": body}
