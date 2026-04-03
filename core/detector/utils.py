import tldextract

def extract_features(url):
    features = {}

    # Length of URL
    features['url_length'] = len(url)

    # HTTPS check
    features['has_https'] = 1 if "https" in url else 0

    # Count dots
    features['dot_count'] = url.count('.')

    # Suspicious keywords
    suspicious_keywords = ['login', 'verify', 'bank', 'secure', 'update']
    features['suspicious_words'] = sum(word in url.lower() for word in suspicious_keywords)

    # Domain length
    ext = tldextract.extract(url)
    features['domain_length'] = len(ext.domain)

    return features


def simple_predict(features):
    score = 0

    if features['url_length'] > 75:
        score += 1
    if features['dot_count'] > 3:
        score += 1
    if features['suspicious_words'] > 0:
        score += 1
    if features['has_https'] == 0:
        score += 1

    return "Phishing" if score >= 2 else "Safe"
