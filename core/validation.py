def validate_criterion(value, requirement):
    if value is None or requirement is None:
        return "unknown"
    direction = requirement.get("direction")
    target = requirement.get("value")
    if target is None:
        return "unknown"
    if direction == "lower":
        return "meets" if value <= target else "deviation"
    elif direction == "higher":
        return "meets" if value >= target else "deviation"
    elif direction == "boolean":
        return "meets" if value == target else "deviation"
    else:
        return "unknown"


