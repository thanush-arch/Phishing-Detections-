"""
IP-based URL Detection Module
Checks if URL uses raw IP address instead of domain name
"""

import re
from urllib.parse import urlparse

def check_ip_based_url(url):
    """
    Check if URL uses IP address instead of domain name
    
    Args:
        url (str): URL to check
        
    Returns:
        tuple: (status, message, score_points)
    """
    try:
        parsed_url = urlparse(url)
        hostname = parsed_url.netloc.split(':')[0]  # Remove port if present
        
        # IPv4 regex pattern
        ipv4_pattern = r'^(?:(?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.){3}(?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)$'
        
        # IPv6 regex pattern (simplified)
        ipv6_pattern = r'^(?:[0-9a-fA-F]{1,4}:){7}[0-9a-fA-F]{1,4}$|^\[.*\]$'
        
        if re.match(ipv4_pattern, hostname) or re.match(ipv6_pattern, hostname):
            return ("DANGEROUS", "IP-based URL detected", 25)
        else:
            return ("OK", "Domain-based URL detected", 0)
            
    except Exception as e:
        return ("ERROR", f"Error checking IP: {str(e)}", 5)