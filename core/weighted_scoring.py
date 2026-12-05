def calculate_weighted_scores(evaluation_result):
    if hasattr(evaluation_result, "model_dump"):
        evaluation_result = evaluation_result.model_dump()

    evaluations = evaluation_result["evaluations"]

    results = {}

    # Collect raw numerical values across all suppliers
    raw_values = {}

    for evaluation in evaluations:
        for criterion in evaluation["criterion"]:
            name = criterion["name"].lower()

            if "landed cost" in name or "delivery time" in name:
                value = criterion["value"]
                status = criterion["status"]

                if (
                    value is not None
                    and status not in ("unknown", "needs_review")
                ):
                    raw_values.setdefault(criterion["name"], []).append(value)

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
            status = criterion["status"]

            total_weight += weight

            # Ignore missing or uncertain values
            if value is None or status in ("unknown", "needs_review"):
                criterion_scores[name] = None
                continue

            # Min-max scaling for raw numerical criteria
            if (
                "landed cost" in name.lower()
                or "delivery time" in name.lower()
            ):
                values = raw_values.get(name, [])

                if not values:
                    score = None
                else:
                    min_value = min(values)
                    max_value = max(values)

                    if max_value == min_value:
                        score = 100
                    else:
                        # Lower value is better
                        score = (
                            (max_value - value)
                            / (max_value - min_value)
                        ) * 100

            else:
                # Gemini already provides a 0–100 qualitative score
                score = max(0, min(100, value))

            criterion_scores[name] = (
                round(score, 2) if score is not None else None
            )

            if score is not None:
                weighted_total += score * weight
                available_weight += weight

        if not abs(total_weight - 100) < 0.001:
            raise ValueError(
                f"Weights for {supplier} must add up to 100"
            )

        final_score = (
            weighted_total / available_weight
            if available_weight > 0
            else None
        )

        results[supplier] = {
            "criterion_scores": criterion_scores,
            "weighted_score": round(final_score, 2)
            if final_score is not None else None,
            "score_coverage": round(
                available_weight / total_weight * 100, 2
            )
        }

    return results
