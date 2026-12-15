"""One explicit opt-in for hosted clients, independent of saved credentials."""
import os


def cloud_enabled() -> bool:
    return os.getenv("USE_AWS", "").strip().lower() == "true"


def _sdk():
    if not cloud_enabled():
        raise RuntimeError("Cloud access disabled in local mode")
    import boto3
    return boto3


def cloud_client(*args, **kwargs):
    return _sdk().client(*args, **kwargs)


def cloud_session(*args, **kwargs):
    return _sdk().Session(*args, **kwargs)
