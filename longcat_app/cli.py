import sys

import requests

from .client import chat_with_longcat


def main() -> int:
    content = "Hello!"
    if len(sys.argv) > 1:
        content = sys.argv[1]

    try:
        result = chat_with_longcat(content=content)
    except RuntimeError as exc:
        print(exc)
        return 1
    except requests.RequestException as exc:
        print(f"Request failed: {exc}")
        return 1

    print(result)
    return 0
