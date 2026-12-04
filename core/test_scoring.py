
from weighted_scoring import calculate_weighted_scores

requirements = {
    "price": {"value": 2100, "direction": "lower"},
    "delivery_days": {"value": 12, "direction": "lower"},
    "warranty": {"value": 2, "direction": "higher"},
    "iso_certified": {"value": True, "direction": "boolean"}
}

quotations = {
    "Supplier A": {
        "price": 2000,
        "delivery_days": 10,
        "warranty": 2,
        "iso_certified": True
    },
    "Supplier B": {
        "price": 1800,
        "delivery_days": 15,
        "warranty": 1,
        "iso_certified": True
    },
    "Supplier C": {
        "price": 2200,
        "delivery_days": 7,
        "warranty": 3,
        "iso_certified": False
    }
}

weights = {
    "price": 40,
    "delivery_days": 25,
    "warranty": 20,
    "iso_certified": 15
}

result = calculate_weighted_scores(
    quotations,
    requirements,
    weights
)

for supplier, details in result.items():
    print("\n", supplier)
    print("Individual scores:", details["criterion_scores"])
    print("Final score:", details["weighted_score"])
    print("Coverage:", details["score_coverage"], "%")
