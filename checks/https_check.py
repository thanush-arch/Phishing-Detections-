"""
HTTPS Security Check Module
Checks if URL uses secure HTTPS protocol
"""

from urllib.parse import urlparse

def check_https(url):
    """
    Check if URL uses HTTPS protocol
    
    Args:
        url (str): URL to check
        
    Returns:
        tuple: (status, message, score_points)
    """
    try:
        parsed_url = urlparse(url)
        scheme = parsed_url.scheme.lower()
        
        if scheme == 'https':
            return ("OK", "HTTPS encryption detected", 0)
        elif scheme == 'http':
            return ("SUSPICIOUS", "No HTTPS encryption (HTTP only)", 10)
        else:
            return ("SUSPICIOUS", f"Unusual protocol: {scheme}", 15)
            
    except Exception as e:
        return ("ERROR", f"Error checking HTTPS: {str(e)}", 5)