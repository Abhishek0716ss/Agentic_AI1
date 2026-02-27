def classify_risk(result):

    if result["eligibility_status"] == "Not Eligible":
        result["risk_level"] = "High"

    elif result["eligibility_status"] == "Partially Eligible":
        result["risk_level"] = "Medium"

    else:
        result["risk_level"] = "Low"

    return result