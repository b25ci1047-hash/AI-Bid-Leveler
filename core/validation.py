def validate_criterion(value, requirement):

    if value is None or requirement is None:
        return "unknown"

    direction = requirement.get("direction")
    target = requirement.get("target")

    if target is None:
        return "unknown"

    if direction == "lower":
        return "meet" if value <= target else "deviation"

    elif direction == "higher":
        return "meet" if value >= target else "deviation"

    elif direction == "boolean":
        return "meet" if value == target else "deviation"

    else:
        return "unknown"


