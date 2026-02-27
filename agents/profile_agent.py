def structure_profile(raw_input):
    return {
        "sector": raw_input.get("sector", "").lower(),
        "years_since_registration": int(raw_input.get("years", 0)),
        "annual_turnover": int(raw_input.get("turnover", 0)),
        "dpiit_registered": raw_input.get("dpiit", False)
    }