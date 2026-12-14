def combine(text_res, url_res, explain_res, lang="en"):

    # Get the risk scores
    text_score = text_res["score"]
    url_score = url_res["score"] if url_res else 0

    # Select the highest risk score
    final_score = max(text_score, url_score)

    # Decide the risk level
    if final_score >= 65:
        risk = "High"
    elif final_score >= 35:
        risk = "Medium"
    else:
        risk = "Low"

    # Collect reasons from all modules
    reasons = []

    for result in [text_res, url_res, explain_res]:
        if result and "reasons" in result:
            for reason in result["reasons"]:
                if reason not in reasons:
                    reasons.append(reason)

    # Give advice based on language
    advice_messages = {
        "en": {
            "High": "Do not click links or share personal information. This may be a scam.",
            "Medium": "Be cautious. Verify the message before taking action.",
            "Low": "No major warning signs detected, but remain careful."
        },
        "hi": {
            "High": "लिंक पर क्लिक न करें और निजी जानकारी साझा न करें।",
            "Medium": "सावधान रहें और पहले संदेश की जांच करें।",
            "Low": "कोई बड़ा खतरा नहीं मिला, फिर भी सावधान रहें।"
        },
        "ml": {
            "High": "ലിങ്കിൽ ക്ലിക്ക് ചെയ്യരുത്. വ്യക്തിഗത വിവരങ്ങൾ പങ്കിടരുത്.",
            "Medium": "ജാഗ്രത പാലിക്കുക. സന്ദേശം പരിശോധിച്ച ശേഷം മാത്രം പ്രവർത്തിക്കുക.",
            "Low": "വലിയ മുന്നറിയിപ്പ് സൂചനകൾ കണ്ടെത്തിയില്ല. എങ്കിലും ജാഗ്രത പാലിക്കുക."
        }
    }

    advice = advice_messages.get(lang, advice_messages["en"])[risk]

    return {
        "risk": risk,
        "score": final_score,
        "reasons": reasons,
        "advice": advice
    }