def validate(validation):
    for result in validation.results:
        direction = result.direction
        target_num = result.target_number
        offer_num = result.offer_number
        status = result.status
        if status in ("unknown", "needs_review", "meets", "deviation"):
            continue
        if (target_num is None or offer_num is None):
            result.status = "needs_review"
            continue
        if direction == "lower":
            final_status = "meets" if offer_num <= target_num else "deviation"
        elif direction == "higher":
            final_status = "meets" if offer_num >= target_num else "deviation"
        elif direction == "boolean":
            final_status = "meets" if offer_num == target_num else "deviation"
        else:
            final_status = "needs_review"
        result.status = final_status
    return validation