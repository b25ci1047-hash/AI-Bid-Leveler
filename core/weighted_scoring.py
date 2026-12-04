
weights = {
    "price": 40,
    "delivery_days": 25,
    "warranty": 20,
    "iso_certified": 15
}


def calculate_weighted_scores(quotations, requirements, weights):

    scores = {}

    total_weight = sum(weights.values())

    if total_weight != 100:
        raise ValueError("Weights must add up to 100")

    # Calculate scores for lower and higher criteria
    for criterion, requirement in requirements.items():

        direction = requirement["direction"]

        values = [
            quotation.get(criterion)
            for quotation in quotations.values()
            if quotation.get(criterion) is not None
            and isinstance(quotation.get(criterion), (int, float))
            and not isinstance(quotation.get(criterion), bool)
        ]

        if direction == "lower" and values:
            best_value = min(values)

        elif direction == "higher" and values:
            best_value = max(values)

        else:
            best_value = None

        # Calculate individual supplier scores
        for supplier, quotation in quotations.items():

            scores.setdefault(supplier, {})

            value = quotation.get(criterion)

            if value is None:
                scores[supplier][criterion] = None

            elif direction == "lower":
                scores[supplier][criterion] = (
                    100 if best_value == 0 and value == 0
                    else (best_value / value * 100)
                    if best_value is not None and value > 0
                    else None
                )

            elif direction == "higher":
                scores[supplier][criterion] = (
                    100 if best_value == 0 and value == 0
                    else (value / best_value * 100)
                    if best_value is not None and best_value > 0
                    else None
                )

            elif direction == "boolean":
                scores[supplier][criterion] = (
                    100 if value == requirement["value"] else 0
                )

            else:
                scores[supplier][criterion] = None

    # Calculate final weighted scores
    results = {}

    for supplier, criterion_scores in scores.items():

        weighted_total = 0
        available_weight = 0

        for criterion, score in criterion_scores.items():

            weight = weights.get(criterion, 0)

            if score is not None:
                weighted_total += score * weight
                available_weight += weight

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
