"""
URL Length Check Module
Flags abnormally long URLs which are often used in phishing
"""

def check_url_length(url):
    """
    Check if URL length exceeds normal thresholds
    
    Args:
        url (str): URL to check
        
    Returns:
        tuple: (status, message, score_points)
    """
    try:
        url_length = len(url)
        
        if url_length > 150:
            return ("DANGEROUS", f"Extremely long URL ({url_length} chars)", 20)
        elif url_length > 75:
            return ("SUSPICIOUS", f"Long URL detected ({url_length} chars)", 10)
        else:
            return ("OK", f"URL length is normal ({url_length} chars)", 0)
            
    except Exception as e:
        return ("ERROR", f"Error checking length: {str(e)}", 5)