"""Read one LinkedIn text post from stdin. Never print the input."""
import json
import re
import sys


def review(text):
    text = text.strip()
    checks = {
        'empty': not text,
        'over_3000': len(text) > 3000,
        'placeholder': re.search(r'{{.*?}}|\[(?:TODO|TBD|insert[^\]]*)\]', text, re.I),
        'email': re.search(r'[\w.+-]+@[\w.-]+\.\w+', text),
        'possible_phone': re.search(r'(?<!\w)\+?\d(?:[ ().-]*\d){9,14}(?!\w)', text),
        'verify_number': re.search(r'\d', text),
    }
    return {'characters': len(text), 'opening_length': len(text.partition('\n')[0]),
            'flags': [key for key, hit in checks.items() if hit]}


if __name__ == '__main__':
    print(json.dumps(review(sys.stdin.read())))
