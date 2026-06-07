import string
import re

def count_specific_word(text: str, search_word: str) -> int:
    """
    Counts the number of occurrences of a specified word in the text.
    Matches are case-insensitive and independent of surrounding punctuation.
    """
    if not text or not search_word:
        return 0
    
    # Normalize text: convert to lowercase and remove punctuation
    clean_text = text.lower().translate(str.maketrans('', '', string.punctuation))
    words = clean_text.split()
    
    return words.count(search_word.lower())


def identify_most_common_word(text: str) -> str or None:
    """
    Identifies the most common word in the text.
    Returns None if the input text is empty or contains no words.
    """
    if not text or not text.strip():
        return None
        
    # Clean and split text into lowercase words
    clean_text = text.lower().translate(str.maketrans('', '', string.punctuation))
    words = clean_text.split()
    
    if not words:
        return None
        
    # Count frequencies using a standard dictionary
    word_counts = {}
    for word in words:
        word_counts[word] = word_counts.get(word, 0) + 1
        
    # Find the word with the highest frequency
    most_common = max(word_counts, key=word_counts.get)
    return most_common


def calculate_average_word_length(text: str) -> float:
    """
    Calculates the average length of words in the text, 
    excluding punctuation marks and special characters.
    """
    if not text or not text.strip():
        return 0.0
        
    # Clean the text to retain only alphanumeric characters and spaces
    clean_text = text.translate(str.maketrans('', '', string.punctuation))
    words = clean_text.split()
    
    if not words:
        return 0.0
        
    total_length = sum(len(word) for word in words)
    return float(total_length / len(words))


def count_paragraphs(text: str) -> int:
    """
    Counts the number of paragraphs in the text.
    Paragraphs are defined by empty lines (one or more) between blocks of text.
    """
    if not text or not text.strip():
        return 1
        
    # Split text by two or more consecutive newlines (handling potential carriage returns)
    paragraphs = re.split(r'\n\s*\n', text.strip())
    
    return len(paragraphs)


def count_sentences(text: str) -> int:
    """
    Counts the number of sentences in the text based on standard terminal punctuation 
    such as periods (.), exclamation marks (!), and question marks (?).
    """
    if not text or not text.strip():
        return 1
        
    # Find all instances of standard sentence-ending punctuation marks
    sentences = re.findall(r'[^.!?]+[.!?]', text)
    
    # Fallback to 1 if text exists but has no terminal punctuation marks
    return max(len(sentences), 1)


# --- Interactive Menu Interface for Verification ---
def main():
    print("=========================================")
    print("         TEXT ANALYSIS SYSTEM            ")
    print("=========================================")
    
    # Sample news article block for testing purposes
    sample_article = (
        "The technological landscape is shifting rapidly. Artificial intelligence continues "
        "to disrupt traditional workflows globally!\n\n"
        "Many organizations are adopting automated solutions to stay competitive. Will this shift "
        "create more opportunities? Only time will tell."
    )
    
    print("Using default sample text for analysis...\n")
    print(f"--- TEXT CONTENT ---\n{sample_article}\n--------------------\n")
    
    # 1. Count Specific Word
    search_term = "solutions"
    word_count = count_specific_word(sample_article, search_term)
    print(f"Occurrences of the word '{search_term}': {word_count}")
    
    # 2. Identify Most Common Word
    common_word = identify_most_common_word(sample_article)
    print(f"Most common word: {common_word}")
    
    # 3. Calculate Average Word Length
    avg_length = calculate_average_word_length(sample_article)
    print(f"Average word length: {avg_length:.2f}")
    
    # 4. Count Paragraphs
    p_count = count_paragraphs(sample_article)
    print(f"Paragraph count: {p_count}")
    
    # 5. Count Sentences
    s_count = count_sentences(sample_article)
    print(f"Sentence count: {s_count}")
    print("=========================================")

if __name__ == "__main__":
    main()