# 🛡️ Phishing Detection System

A powerful command-line tool that analyzes URLs for phishing indicators using multiple detection techniques.

## ✨ Features

- **IP-based URL Detection** - Flags URLs using raw IP addresses
- **Suspicious Domain Detection** - Identifies typosquatting and lookalike domains
- **URL Length Analysis** - Detects abnormally long URLs
- **Security Protocol Check** - Verifies HTTPS usage
- **URL Shortener Detection** - Identifies known shortening services
- **Blacklist Verification** - Checks against known malicious domains
- **Accurate Risk Assessment** - Provides clear status: Legitimate, Suspicious, or Fake Domain

## 🚀 Quick Start

### Installation

```bash
# Clone the repository
git clone <repository-url>
cd phishing-detection-system

# Install dependencies
pip install -r requirements.txt
```

### Usage

```bash
# Analyze a URL
python main.py --url https://example.com

# Examples with different risk levels
python main.py --url https://google.com                    # Safe
python main.py --url http://192.168.1.1/login             # Dangerous
python main.py --url https://paypa1-login.com             # Dangerous
python main.py --url https://bit.ly/xyz123                # Suspicious
```

## 📊 Sample Output

```
============================================================
🛡️  PHISHING DETECTION SYSTEM v1.0
============================================================

🔍 Analyzing URL: https://paypa1-secure.com/login
============================================================
[!] Typosquatting detected: paypa1-secure.com → DANGEROUS
[✓] URL length is normal (35 chars)          → OK
[✓] HTTPS encryption detected                → OK
[✓] No URL shortener detected                → OK
[!] Domain found in blacklist               → DANGEROUS
[!] Suspicious keyword in domain: secure     → SUSPICIOUS

============================================================
📊 ANALYSIS SUMMARY
============================================================
Risk Score: 102/100
Risk Factors Found: 3

⚠️  Risk Factors Detected:
  1. Typosquatting detected: paypa1-secure.com (mimics paypal.com)
  2. Domain found in blacklist: paypa1-secure.com
  3. Suspicious keyword in domain: secure

STATUS: Fake Domain
Final Verdict: DANGEROUS

🚨 DO NOT VISIT - This URL shows multiple indicators of being a phishing site
```

## 🔍 Detection Methods

| Check Type | Description | Risk Points |
|------------|-------------|-------------|
| IP-based URL | Detects raw IP addresses instead of domains | 25 |
| Long URLs | Flags URLs > 75 chars (suspicious) or > 150 chars (dangerous) | 10-20 |
| HTTP vs HTTPS | Checks for secure protocol usage | 10 |
| URL Shorteners | Identifies known shortening services | 15 |
| Domain Blacklist | Checks against known malicious domains | 50 |
| Suspicious Domains | Detects typosquatting and suspicious patterns | 12-40 |

## 📁 Project Structure

```
phishing-detection-system/
├── main.py                    # CLI entry point
├── requirements.txt           # Python dependencies
├── README.md                 # Documentation
├── PRD.md                    # Product Requirements
├── checks/                   # Detection modules
│   ├── __init__.py
│   ├── ip_check.py           # IP-based URL detection
│   ├── length_check.py       # URL length analysis
│   ├── https_check.py        # HTTPS security check
│   ├── shortener_check.py    # URL shortener detection
│   ├── blacklist_check.py    # Blacklist verification
│   └── domain_check.py       # Suspicious domain detection
└── data/
    └── blacklist.txt         # Known malicious domains
```

## 🎯 Exit Codes

- `0` - Safe URL
- `1` - Suspicious URL
- `2` - Dangerous URL
- `130` - Interrupted by user

## 🛠️ Requirements

- Python 3.8+
- colorama (for colored output)
- requests (for HTTP functionality)

## 📝 Adding Custom Domains

Edit `data/blacklist.txt` to add known malicious domains:

```
# Add one domain per line
malicious-site.com
fake-bank.net
phishing-example.org
```

## 🧪 Testing Examples

```bash
# Test legitimate sites
python main.py --url https://google.com
python main.py --url https://github.com

# Test suspicious indicators
python main.py --url http://example.com          # HTTP only
python main.py --url https://bit.ly/test         # URL shortener
python main.py --url https://very-long-suspicious-url-with-many-characters.com

# Test dangerous patterns
python main.py --url http://192.168.1.1          # IP-based
python main.py --url https://paypa1.com          # Typosquatting
python main.py --url https://fake-bank-login.net # Blacklisted
```

## 🔮 Future Enhancements

- Machine learning integration
- Browser extension
- Real-time threat intelligence APIs
- REST API support
- Logging and scan history

## 📜 License

This project is open source and available under the MIT License.