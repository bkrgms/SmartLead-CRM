import re

def classify(text: str) -> str:
    
    normalized = text.translate(str.maketrans({'I': 'ı', 'İ': 'i'})).lower()
    rules = {
        'pricing': ('fiyat', 'ücret', 'ne kadar', 'ödeme'),
        'appointment': ('randevu', 'müsait', 'tarih'),
        'documents': ('evrak', 'belge', 'pasaport'),
        'application': ('başvuru', 'vize', 'schengen'),
    }
    for category, keywords in rules.items():
        if any(re.search(r'(?<!\w)' + re.escape(word), normalized) for word in keywords):
            return category
    return 'other'
