from diskcache import Cache
import hashlib

cache = Cache("cache")


def _key(
    prompt: str
):

    return hashlib.md5(
        prompt.lower().strip().encode()
    ).hexdigest()


def get_cached_response(
    prompt: str
):

    return cache.get(
        _key(prompt)
    )


def save_response(
    prompt: str,
    response: str
):

    cache.set(
        _key(prompt),
        response,
        expire=86400
    )