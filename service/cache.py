"""Read the cache connection that the deploy template does not know about."""

import os

CACHE_URL = os.environ["CACHE_URL"]


def get(key):
    """Return the cached value for a key."""
    return f"{CACHE_URL}/get/{key}"
