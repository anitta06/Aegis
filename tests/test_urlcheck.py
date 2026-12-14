
import sys
import os

# Allow Python to find urlcheck.py in the parent folder
sys.path.insert(
    0,
    os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
)

from urlcheck import check_url


def run_tests():

    # 1. IP address
    assert check_url("http://192.168.1.1")["score"] >= 35

    # 2. Punycode
    assert check_url("https://xn--80ak6aa92e.com")["score"] >= 30

    # 3. URL shortener
    assert check_url("https://bit.ly/x")["score"] >= 25

    # 4. Suspicious TLD
    assert check_url("https://example.xyz")["score"] >= 20

    # 5. Lookalike brand
    assert check_url("https://sbi-kyc.com")["score"] >= 25

    # 6. No HTTPS
    assert check_url("http://example.com")["score"] >= 10

    # 7. @ symbol
    assert check_url("http://user@example.com")["score"] >= 15

    # 8. Many subdomains
    assert check_url(
        "https://a.b.c.example.com"
    )["score"] >= 10

    # 9. Long path
    long_url = "https://example.com/" + "a" * 60
    assert check_url(long_url)["score"] >= 5

    # 10. Hex encoding
    assert check_url(
        "https://example.com/%2Fadmin"
    )["score"] >= 10

    # 11. Genuine SBI domain
    assert check_url("https://sbi.co.in")["score"] < 20

    # 12. Genuine Amazon domain
    assert check_url("https://www.amazon.in")["score"] < 20

    print("All 12 tests passed successfully!")


if __name__ == "__main__":
    run_tests()
