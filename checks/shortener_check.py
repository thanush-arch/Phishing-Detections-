"""
URL Shortener Detection Module
Identifies known URL shortening services
"""

from urllib.parse import urlparse

def check_url_shortener(url):
    """
    Check if URL uses a known shortening service
    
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
        
        # Known URL shortening services
        shorteners = {
            'bit.ly', 'tinyurl.com', 'short.link', 'ow.ly', 't.co',
            'goo.gl', 'buff.ly', 'adf.ly', 'bl.ink', 'lnk.bio',
            'linktr.ee', 'cutt.ly', 'rebrand.ly', 'clickmeter.com',
            's2r.co', 'clk.im', 'db.tt', 'qr.ae', 'adf.ly',
            'bc.vc', 'budurl.com', 'clicky.me', 'cur.lv',
            'fb.me', 'git.io', 'href.in', 'is.gd', 'j.mp',
            'lnkd.in', 'mcaf.ee', 'ity.im', 'q.gs', 'shar.es',
            'su.pr', 'tr.im', 'tweez.me', 'twitthis.com',
            'u.to', 'yfrog.com', 'tiny.cc', 'snipurl.com',
            'short.ie', 'url.ie', 'ziplinks.net'
        }
        
        if domain in shorteners:
            return ("SUSPICIOUS", f"URL shortener detected: {domain}", 15)
        else:
            return ("OK", "No URL shortener detected", 0)
            
    except Exception as e:
        return ("ERROR", f"Error checking shorteners: {str(e)}", 5)