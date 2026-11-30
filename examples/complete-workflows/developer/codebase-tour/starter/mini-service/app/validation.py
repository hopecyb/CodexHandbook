def owner_from_query(query):
    if set(query) != {"owner"}:
        raise ValueError("owner is required; extra query fields are rejected")
    owner = query["owner"]
    if owner not in {"team-a", "team-b"}:
        raise ValueError("unknown owner")
    return owner
