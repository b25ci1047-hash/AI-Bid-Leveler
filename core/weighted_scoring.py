def calculate_weighted_scores(evaluation_result):
    if hasattr(evaluation_result, "model_dump"):
        evaluation_result = evaluation_result.model_dump()
    evaluations = evaluation_result["evaluations"]
    results = {}
    raw_values = {}

    for evaluation in evaluations:
        for criterion in evaluation["criterion"]:
            name = criterion["name"]
            direction = criterion["direction"]
            value = criterion["value"]
            status = criterion["status"]
            if (direction in ("lower", "higher") and value is not None and status not in ("unknown", "needs_review")):
                raw_values.setdefault(name, []).append(value)

    for evaluation in evaluations:
        supplier = evaluation["name"]
        criterion_scores = {}
        weighted_total = 0
        available_weight = 0
        total_weight = 0
        for criterion in evaluation["criterion"]:
            name = criterion["name"]
            weight = criterion["weight"]
            value = criterion["value"]
            direction = criterion["direction"]
            status = criterion["status"]
            total_weight += weight
            if value is None or status in ("unknown", "needs_review"):
                criterion_scores[name] = None
                continue
            if direction in ("lower", "higher"):
                values = raw_values.get(name, [])
                if not values:
                    score = None
                else:
                    min_value = min(values)
                    max_value = max(values)
                    if max_value == min_value:
                        score = 100
                    elif direction == "lower":
                        score = ((max_value - value)/ (max_value - min_value)) * 100
                    else:
                        score = ((value - min_value)/ (max_value - min_value)) * 100
            elif direction == "boolean":
                score = max(0, min(100, value))
            else:
                raise ValueError(
                    f"Invalid direction '{direction}' "
                    f"for criterion '{name}'."
                )
            criterion_scores[name] = (round(score, 2) if score is not None else None)
            if score is not None:
                weighted_total += score * weight
                available_weight += weight
        final_score = (weighted_total / available_weight if available_weight > 0 else None)
        score_coverage = ((available_weight / total_weight) * 100 if total_weight > 0 else 0)
        results[supplier] = {
            "criterion_scores": criterion_scores,
            "weighted_score": (round(final_score, 2) if final_score is not None else None),
            "score_coverage": round(score_coverage, 2)
        }

    return results
