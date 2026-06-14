"""
Suspicious Domain Detection Module
Detects misspelled or lookalike domains that mimic legitimate sites
"""

import re
from urllib.parse import urlparse

def check_suspicious_domain(url):
    """
    Check for suspicious domain patterns and lookalike domains
    
    Args:
        url (str): URL to check
        
    Returns:
        tuple: (status, message, score_points)
    """
    try:
        parsed_url = urlparse(url)
        domain = parsed_url.netloc.lower()
        
        # Remove 'www.' prefix and port
        if domain.startswith('www.'):
            domain = domain[4:]
        domain = domain.split(':')[0]
        
        # Known legitimate domains with common typos/variants
        legitimate_domains = {
            'google.com': ['goog1e.com', 'googIe.com', 'g00gle.com', 'google.co'],
            'amazon.com': ['arnazon.com', 'amazom.com', 'amaz0n.com', 'amazon.co'],
            'paypal.com': ['paypa1.com', 'paypaI.com', 'payp4l.com', 'paypal.co'],
            'microsoft.com': ['microsoftt.com', 'microsooft.com', 'microsft.com'],
            'apple.com': ['app1e.com', 'appIe.com', 'appl3.com', 'apple.co'],
            'facebook.com': ['facebook.co', 'fac3book.com', 'faceb00k.com'],
            'instagram.com': ['inst4gram.com', 'instqgram.com', 'instagram.co'],
            'twitter.com': ['twiter.com', 'twiiter.com', 'twitter.co'],
            'linkedin.com': ['linkedln.com', 'linkedin.co', 'linked1n.com'],
            'netflix.com': ['netfl1x.com', 'netflix.co', 'netfIix.com'],
            'yahoo.com': ['yah00.com', 'yahoo.co', 'yaho0.com'],
            'ebay.com': ['3bay.com', 'ebay.co', 'ebey.com']
        }
        
        # Check for suspicious patterns
        suspicious_patterns = [
            r'.*-(?:login|secure|verify|account|support|update)\..*',  # Hyphenated suspicious terms
            r'.*(?:verify|secure|login|account|update)-.*\..*',        # Terms before domain
            r'.*\d+.*\.(?:com|net|org)$',                             # Numbers mixed with letters
            r'.*(?:app1e|goog1e|paypa1|arnazon|microsoftt).*',        # Common character substitutions
            r'.*-(?:banking|payment|billing|security)\..*',           # Financial terms
            r'.*\.(?:tk|ml|ga|cf)$'                                    # Suspicious TLDs
        ]
        
        # Check against known typosquatting patterns
        for legit_domain, variants in legitimate_domains.items():
            if domain in variants:
                return ("DANGEROUS", f"Typosquatting detected: {domain} (mimics {legit_domain})", 40)
        
        # Check suspicious patterns
        for pattern in suspicious_patterns:
            if re.match(pattern, domain):
                return ("SUSPICIOUS", f"Suspicious domain pattern: {domain}", 15)
        
        # Check for excessive subdomains (more than 3)
        subdomain_count = domain.count('.')
        if subdomain_count > 3:
            return ("SUSPICIOUS", f"Excessive subdomains ({subdomain_count})", 10)
        
        # Check for suspicious keywords in domain
        suspicious_keywords = [
            'secure', 'verify', 'login', 'account', 'update', 'confirm',
            'banking', 'payment', 'billing', 'support', 'suspended',
            'winner', 'prize', 'reward', 'gift', 'survey', 'free'
        ]
        
        for keyword in suspicious_keywords:
            if keyword in domain:
                return ("SUSPICIOUS", f"Suspicious keyword in domain: {keyword}", 12)
        
        return ("OK", "Domain appears legitimate", 0)
        
    except Exception as e:
        return ("ERROR", f"Error checking domain: {str(e)}", 5)