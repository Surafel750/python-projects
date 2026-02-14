"""Analyze any text: word count, readability, frequency, and more."""
import sys
import re
from collections import Counter
from pathlib import Path


def analyze(text: str) -> dict:
    words = re.findall(r'\b\w+\b', text.lower())
    sentences = re.split(r'[.!?]+', text)
    sentences = [s.strip() for s in sentences if s.strip()]
    paragraphs = [p for p in text.split('\n\n') if p.strip()]

    freq = Counter(words)
    stop_words = {'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'is', 'it', 'this', 'that'}
    keywords = {w: c for w, c in freq.most_common(20) if w not in stop_words}

    avg_word_len = sum(len(w) for w in words) / len(words) if words else 0
    avg_sentence_len = len(words) / len(sentences) if sentences else 0

    return {
        'characters': len(text),
        'words': len(words),
        'sentences': len(sentences),
        'paragraphs': len(paragraphs),
        'unique_words': len(set(words)),
        'avg_word_length': round(avg_word_len, 2),
        'avg_sentence_length': round(avg_sentence_len, 1),
        'top_keywords': list(keywords.items())[:10],
        'reading_time_min': round(len(words) / 200, 1),
    }


def print_report(stats: dict) -> None:
    print("\n=== Text Analysis Report ===")
    print(f"Characters      : {stats['characters']}")
    print(f"Words           : {stats['words']}")
    print(f"Unique words    : {stats['unique_words']}")
    print(f"Sentences       : {stats['sentences']}")
    print(f"Paragraphs      : {stats['paragraphs']}")
    print(f"Avg word length : {stats['avg_word_length']} chars")
    print(f"Avg sentence    : {stats['avg_sentence_length']} words")
    print(f"Reading time    : ~{stats['reading_time_min']} min")
    print("\nTop Keywords:")
    for word, count in stats['top_keywords']:
        bar = '█' * min(count, 30)
        print(f"  {word:<20} {bar} {count}")


if __name__ == '__main__':
    if len(sys.argv) > 1 and Path(sys.argv[1]).exists():
        text = Path(sys.argv[1]).read_text(encoding='utf-8')
    else:
        print("Paste your text (Ctrl+D to finish):")
        text = sys.stdin.read()
    print_report(analyze(text))
