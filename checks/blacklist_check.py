"""
Blacklist Check Module
Checks URL against local blacklist of known phishing domains
"""

import os
from urllib.parse import urlparse

def load_blacklist():
    """Load blacklist from local file"""
    blacklist = set()
    blacklist_file = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data', 'blacklist.txt')
    
    try:
        with open(blacklist_file, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith('#'):
                    blacklist.add(line.lower())
    except FileNotFoundError:
        pass  # No blacklist file found
    except Exception as e:
        print(f"Warning: Error loading blacklist - {str(e)}")
    
    return blacklist

def check_blacklist(url):
    """
    Check if URL domain is in the blacklist
    
    Args:
        url (str): URL to check
        
    Returns:
        tuple: (status, message, score_points)
    """
    try:
        parsed_url = urlparse(url)
        domain = parsed_url.netloc.lower()
        
        # Remove 'www.' prefix if present
        if domain.startswith('www.'):
            domain = domain[4:]
        
        # Remove port if present
        domain = domain.split(':')[0]
        
        blacklist = load_blacklist()
        
        if domain in blacklist:
            return ("DANGEROUS", f"Domain found in blacklist: {domain}", 50)
        else:
            return ("OK", "Domain not in blacklist", 0)
            
    except Exception as e:
        return ("ERROR", f"Error checking blacklist: {str(e)}", 5)