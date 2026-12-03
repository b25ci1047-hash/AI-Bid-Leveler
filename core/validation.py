def validate(validation):
    for result in validation.results:
        direction = result.direction
        target = result.target
        supplier_value = result.supplier_value
        status = result.status
        if status in ("unknown", "needs_review"):
            continue
        if target is None or supplier_value is None:
            result.status = "needs_review"
            continue
        if direction == "lower":
            target = float(target)
            supplier_value = float(supplier_value)
            final_status = "meets" if supplier_value <= target else "deviation"
        elif direction == "higher":
            target = float(target)
            supplier_value = float(supplier_value)
            final_status = "meets" if supplier_value >= target else "deviation"
        elif direction == "boolean":
            final_status = "meets" if supplier_value == target else "deviation"
        else:
            final_status = "needs_review"
        result.status = final_status
    return validation