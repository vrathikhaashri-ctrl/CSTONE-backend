def calculate_co2_drop(initial, final):
    return initial - final


def predict_strength(co2_drop):
    if co2_drop > 100:
        return "High Strength Jalli"
    elif co2_drop > 50:
        return "Medium Strength Jalli"
    else:
        return "Low Strength Jalli"


def calculate_carbon_credits(co2_drop):
    # Demo logic
    return co2_drop / 1000


def get_quality_status(strength):
    if strength == "High Strength Jalli":
        return "Excellent"
    elif strength == "Medium Strength Jalli":
        return "Acceptable"
    else:
        return "Poor"