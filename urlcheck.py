
from url_features import extract_url_features


# Importance (weight) of each suspicious feature
WEIGHTS = {
    "has_ip_host": 35,
    "has_punycode": 30,
    "is_shortener": 25,
    "suspicious_tld": 20,
    "lookalike_brand": 25,
    "no_https": 10,
    "has_at_symbol": 15,
    "has_many_subdomains": 10,
    "has_long_path": 5,
    "has_hex_encoding": 10
}


# Human-readable explanations
REASONS = {
    "has_ip_host": "URL uses an IP address instead of a domain",
    "has_punycode": "URL contains a punycode domain",
    "is_shortener": "URL uses a known URL shortening service",
    "suspicious_tld": "URL uses a suspicious top-level domain",
    "lookalike_brand": "URL may be impersonating a known brand",
    "no_https": "URL does not use HTTPS",
    "has_at_symbol": "URL contains an @ symbol",
    "has_many_subdomains": "URL contains too many subdomains",
    "has_long_path": "URL contains an unusually long path",
    "has_hex_encoding": "URL contains hexadecimal encoding"
}


def check_url(url: str) -> dict:

    # Step 1: Extract features
    features = extract_url_features(url)

    # Step 2: Start with zero risk
    score = 0

    reasons = []

    # Step 3: Check each feature
    for feature, weight in WEIGHTS.items():

        if features[feature] == 1:

            # Add the feature's weight
            score += weight

            # Add explanation
            reasons.append(REASONS[feature])

    # Step 4: Restrict score to 100
    score = min(score, 100)

    # Step 5: Flags contain the same explanations
    flags = reasons.copy()

    # Step 6: Return the result
    return {
        "score": score,
        "reasons": reasons,
        "flags": flags
    }
