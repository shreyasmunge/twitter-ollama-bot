def is_valid_tweet(text: str) -> bool:
    if len(text) > 250:
        return False
    if "—" not in text:
        return False
    if "#" not in text:
        return False
    return True
