from diskcache import Cache

cache = Cache("cache")


def get_cached_response(prompt: str):
    return cache.get(prompt)


def save_response(
    prompt: str,
    response: str
):
    cache.set(
        prompt,
        response,
        expire=86400
    )