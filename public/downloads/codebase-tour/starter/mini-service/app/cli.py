import json
import sys

from .http import parse_request
from .responses import response
from .router import dispatch


def main():
    try:
        request = parse_request(json.loads(sys.stdin.read()))
    except (ValueError, TypeError):
        print(json.dumps(response(400, {"error": "invalid request"}), ensure_ascii=False, sort_keys=True))
        return 2
    result = dispatch(request)
    print(json.dumps(result, ensure_ascii=False, sort_keys=True))
    return 0
