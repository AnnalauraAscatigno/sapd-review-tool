import json

DEFAULT_CONFIG = {"title_threshold": 0.9}


def load_config(path="config.json"):
    config = dict(DEFAULT_CONFIG)
    try:
        with open(path, encoding="utf-8") as f:
            config.update(json.load(f))
    except FileNotFoundError:
        pass
    threshold = config["title_threshold"]
    if isinstance(threshold, bool) or not isinstance(threshold, (int, float)) or not 0 <= threshold <= 1:
        raise ValueError("title_threshold must be a number between 0 and 1")
    return config