print("USING DETERMINISTIC ELIGIBILITY ENGINE")

def evaluate(profile, schemes):

    if not schemes:
        return None

    scheme = schemes[0]

    gaps = []
    matched = 0
    total_rules = len(scheme["eligibility"])

    for rule in scheme["eligibility"]:
        rule_lower = rule.lower()

        if "less than 2 years" in rule_lower:
            if profile["years_since_registration"] < 2:
                matched += 1
            else:
                gaps.append("Startup must be less than 2 years old")

        elif "dpiit" in rule_lower:
            if profile["dpiit_registered"]:
                matched += 1
            else:
                gaps.append("DPIIT registration missing")

        elif "annual turnover" in rule_lower:
            if profile["annual_turnover"] < 10000000:
                matched += 1
            else:
                gaps.append("Annual turnover exceeds limit")

    if matched == total_rules:
        status = "Eligible"
    elif matched > 0:
        status = "Partially Eligible"
    else:
        status = "Not Eligible"

    confidence = round(matched / total_rules, 2)

    return {
        "scheme_name": scheme["scheme_name"],
        "eligibility_status": status,
        "qualification_gaps": gaps,
        "required_documents": scheme.get("required_documents", []),
        "confidence_score": confidence
    }