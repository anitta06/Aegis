
import re
import ipaddress
from urllib.parse import urlsplit
import tldextract


# Extract domain information without requiring an internet connection
extractor = tldextract.TLDExtract(suffix_list_urls=None)


# Known URL shorteners
SHORTENERS = {
    "bit.ly",
    "tinyurl.com",
    "t.co",
    "goo.gl",
    "ow.ly",
    "is.gd",
    "buff.ly"
}


# Suspicious top-level domains
SUSPICIOUS_TLDS = {
    "xyz", "top", "tk", "ml", "ga",
    "cf", "gq", "click", "live"
}


# Brands commonly impersonated in scam URLs
BRANDS = {
    "sbi", "hdfc", "icici", "axis",
    "paytm", "phonepe", "gpay",
    "amazon", "flipkart", "irctc", "lic"
}


# Official domains for the brands above
OFFICIAL_DOMAINS = {
    "sbi": ["sbi.co.in"],
    "hdfc": ["hdfcbank.com"],
    "icici": ["icicibank.com"],
    "axis": ["axisbank.com"],
    "paytm": ["paytm.com"],
    "phonepe": ["phonepe.com"],
    "gpay": ["google.com"],
    "amazon": ["amazon.in", "amazon.com"],
    "flipkart": ["flipkart.com"],
    "irctc": ["irctc.co.in"],
    "lic": ["licindia.in"]
}


def extract_url_features(url):

    # Handle empty input
    if not isinstance(url, str) or not url.strip():
        raise ValueError("URL must be a non-empty string")

    url = url.strip()

    # Add // when the URL has no scheme so urlsplit
    # can correctly identify the hostname
    parsed = urlsplit(url if "://" in url else "//" + url)

    hostname = (parsed.hostname or "").lower()
    path = parsed.path or ""

    # Extract registered domain and public suffix
    ext = extractor(hostname)

    registered_domain = (
        f"{ext.domain}.{ext.suffix}" if ext.suffix
        else ext.domain
    )

    # Feature 1: IP address used as hostname
    try:
        ipaddress.ip_address(hostname)
        has_ip_host = 1
    except ValueError:
        has_ip_host = 0

    # Feature 2: Punycode domain
    has_punycode = int("xn--" in hostname)

    # Feature 3: URL shortener
    is_shortener = int(hostname in SHORTENERS)

    # Feature 4: Suspicious top-level domain
    tld = ext.suffix.split(".")[-1] if ext.suffix else ""
    suspicious_tld = int(tld in SUSPICIOUS_TLDS)

    # Feature 5: Brand impersonation
    lookalike_brand = 0

    for brand in BRANDS:
        if brand in ext.domain:
            official = OFFICIAL_DOMAINS.get(brand, [])

            is_official = any(
                hostname == domain or hostname.endswith("." + domain)
                for domain in official
            )

            if not is_official:
                lookalike_brand = 1
                break

    # Feature 6: HTTPS check
    no_https = int(parsed.scheme.lower() != "https")

    # Feature 7: @ symbol in URL authority
    has_at_symbol = int("@" in parsed.netloc)

    # Feature 8: Too many subdomains
    subdomain_count = (
        len(ext.subdomain.split("."))
        if ext.subdomain else 0
    )
    has_many_subdomains = int(subdomain_count > 2)

    # Feature 9: Unusually long URL path
    has_long_path = int(len(path) > 50)

    # Feature 10: Hexadecimal URL encoding
    has_hex_encoding = int(
        bool(re.search(r"%[0-9a-fA-F]{2}", url))
    )

    # Feature 11: Hostname length
    domain_length = len(hostname)

    # Feature 12: URL path length
    path_length = len(path)

    return {
        "has_ip_host": has_ip_host,
        "has_punycode": has_punycode,
        "is_shortener": is_shortener,
        "suspicious_tld": suspicious_tld,
        "lookalike_brand": lookalike_brand,
        "no_https": no_https,
        "has_at_symbol": has_at_symbol,
        "has_many_subdomains": has_many_subdomains,
        "has_long_path": has_long_path,
        "has_hex_encoding": has_hex_encoding,
        "domain_length": domain_length,
        "path_length": path_length
    }
