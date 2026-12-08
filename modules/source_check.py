from urllib.parse import urlparse
import os
TRUSTED_FILE = os.path.join("data","trusted_sources.txt")

def load_trusted_sources():
    if not os.path.exists(TRUSTED_FILE):
        return []
    with open(TRUSTED_FILE,"r",encoding="utf-8") as f:
        return [line.strip().lower() for line in f if line.strip()]

def domain_from_url(url):
    try:
        d = urlparse(url).netloc.lower()
        if d.startswith("www."): d = d[4:]
        return d
    except:
        return url.lower()

def check_source(url_or_domain):
    domain = domain_from_url(url_or_domain)
    trusted = load_trusted_sources()
    if domain in trusted:
        return "Verified Real News Source"
    if domain.endswith(".gov") or ".gov." in domain:
        return "Verified Government Source"
    if any(x in domain for x in ["blog","wordpress","blogspot","medium"]):
        return "Unverified / Blog - Low Reliability"
    if any(x in domain for x in ["news","daily","times","post","press","tribune"]):
        return "Unverified / Possibly News-like - Needs ML check"
    return "Unknown / Possibly Fake Source"
