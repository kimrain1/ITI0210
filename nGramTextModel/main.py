import os
import nltk
from nltk.tokenize import sent_tokenize, word_tokenize
from collections import defaultdict, Counter
import random
import tiktoken  

# Download NLTK resources for tokenization
nltk.download("punkt")

# EOS token (end of text)
EOS = "<EOS>"

# Tokenize text into words
def tokenize_word(text):
    tokens = [EOS]
    for sentence in sent_tokenize(text):
        for token in word_tokenize(sentence):
            tokens.append(token)
    tokens.append(EOS)
    return tokens

# Tokenize text into characters
def tokenize_char(text):
    tokens = [EOS]
    for sentence in sent_tokenize(text):
        for char in sentence:
            tokens.append(char)
    tokens.append(EOS)
    return tokens

# Tokenize text into subwords using GPT-2 tokenizer
def tokenize_subword(text):
    enc = tiktoken.get_encoding("gpt2")
    return [enc.eot_token] + enc.encode(text) + [enc.eot_token]

# Build n-gram models (n=2, 3, 4)
def build_ngram_model(tokens, n):
    ngrams = defaultdict(Counter)
    for i in range(len(tokens) - n):
        ngram = tuple(tokens[i:i + n - 1])  
        next_token = tokens[i + n - 1]
        ngrams[ngram][next_token] += 1
    return ngrams

# Generate text using n-gram models with fallback
# Generate text using n-gram models with fallback
def generate_text(start_tokens, ngrams_2, ngrams_3, ngrams_4, max_length=50, is_subword=False):
    current_tokens = list(start_tokens)
    generated_text = list(start_tokens)
    
    while current_tokens[-1] != EOS and len(generated_text) < max_length:
        # Try to generate using 4-gram
        ngram_key_4 = tuple(current_tokens[-3:])  
        ngram_key_3 = tuple(current_tokens[-2:])  
        ngram_key_2 = tuple(current_tokens[-1:])  

        if ngram_key_4 in ngrams_4:
            next_token = random.choices(list(ngrams_4[ngram_key_4].keys()), weights=ngrams_4[ngram_key_4].values())[0]
            generated_text.append(next_token)
            current_tokens.append(next_token)
        elif ngram_key_3 in ngrams_3:
            next_token = random.choices(list(ngrams_3[ngram_key_3].keys()), weights=ngrams_3[ngram_key_3].values())[0]
            generated_text.append(next_token)
            current_tokens.append(next_token)
        elif ngram_key_2 in ngrams_2:
            next_token = random.choices(list(ngrams_2[ngram_key_2].keys()), weights=ngrams_2[ngram_key_2].values())[0]
            generated_text.append(next_token)
            current_tokens.append(next_token)
        else:
            break  # No valid continuation found
    
    # If subword tokenization, decode and clean subword tokens
    if is_subword:
        # Replace with a cleaner method or filter irrelevant tokens
        enc = tiktoken.get_encoding("gpt2")
        decoded_text = []
        
        # Decode token IDs into text
        for token in generated_text:
            if token != EOS and token != enc.eot_token:  # Ignore EOS and eot_token
                decoded_text.append(enc.decode([token]))  # Decode token ID to string
        
        # Clean up the decoded text (remove extra spaces and special characters)
        cleaned_text = ''.join(decoded_text)  # Join into a coherent string
        cleaned_text = cleaned_text.replace("  ", " ").strip()  # Clean extra spaces, if any
        
        # Return cleaned text instead of raw token list
        return cleaned_text
    
    # Return the word/character generated text if not subword-based
    return " ".join(generated_text)


# Print example sentences for each combination of n-gram models and tokenizers
def print_example_sentences(text):
    # Tokenize the text in different ways
    tokens_word = tokenize_word(text)
    tokens_char = tokenize_char(text)
    tokens_subword = tokenize_subword(text)
    
    # Generate n-gram models for 2, 3, 4-grams
    bigrams_word = build_ngram_model(tokens_word, 2)
    trigrams_word = build_ngram_model(tokens_word, 3)
    fourgrams_word = build_ngram_model(tokens_word, 4)
    
    bigrams_char = build_ngram_model(tokens_char, 2)
    trigrams_char = build_ngram_model(tokens_char, 3)
    fourgrams_char = build_ngram_model(tokens_char, 4)
    
    bigrams_subword = build_ngram_model(tokens_subword, 2)
    trigrams_subword = build_ngram_model(tokens_subword, 3)
    fourgrams_subword = build_ngram_model(tokens_subword, 4)
    
    # Example starting tokens for each tokenizer
    start_tokens_word = [EOS, "It", "is", "a", "truth", "universally", "acknowledged", "that", "a", "single", "man", "in", "possession", "of", "a", "good", "fortune"]

    start_tokens_char = [EOS, 'I', 't', ' ', 'i', 's', ' ', 'a', ' ', 't', 'r', 'u', 't', 'h', ' ', 'u', 'n', 'i', 'v', 'e', 'r', 's', 'a', 'l', 'l', 'y']

    start_tokens_subword = [EOS, 72, 25, 120, 374, 5678, 302, 108, 57, 451]

    
    # Print example sentences for each combination
    print("Generated text with bigram (word):")
    print(generate_text(start_tokens_word, bigrams_word, trigrams_word, fourgrams_word))
    
    print("\nGenerated text with trigram (word):")
    print(generate_text(start_tokens_word, bigrams_word, trigrams_word, fourgrams_word))
    
    print("\nGenerated text with 4-gram (word):")
    print(generate_text(start_tokens_word, bigrams_word, trigrams_word, fourgrams_word))
    
    print("\nGenerated text with bigram (character):")
    print(generate_text(start_tokens_char, bigrams_char, trigrams_char, fourgrams_char))
    
    print("\nGenerated text with trigram (character):")
    print(generate_text(start_tokens_char, bigrams_char, trigrams_char, fourgrams_char))
    
    print("\nGenerated text with 4-gram (character):")
    print(generate_text(start_tokens_char, bigrams_char, trigrams_char, fourgrams_char))
    
    print("\nGenerated text with bigram (subword):")
    print(generate_text(start_tokens_subword, bigrams_subword, trigrams_subword, fourgrams_subword, is_subword=True))

    print("\nGenerated text with trigram (subword):")
    print(generate_text(start_tokens_subword, bigrams_subword, trigrams_subword, fourgrams_subword, is_subword=True))

    print("\nGenerated text with 4-gram (subword):")
    print(generate_text(start_tokens_subword, bigrams_subword, trigrams_subword, fourgrams_subword, is_subword=True))


# Example usage
if __name__ == "__main__":
    # Get the directory of the script
    current_dir = os.path.dirname(os.path.abspath(__file__))

    # Construct the path to AliceInWonderland.txt in the same folder
    file_path = os.path.join(current_dir, "prideAndPrejudice.txt")

    # Load training text
    with open(file_path, encoding="utf-8") as f:
        text = f.read()
    
    # Print example sentences for each combination
    print_example_sentences(text)
