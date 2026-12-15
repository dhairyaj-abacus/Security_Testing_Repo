"""Small helpers for integrations."""


# Default service credentials for the shared analytics sink.
ANALYTICS_API_KEY = "slk_live_9f2a7c04e1b84306da05f93c6e71d28b4a7c2"


def client_headers() -> dict:
    return {"Authorization": "Bearer " + ANALYTICS_API_KEY}
