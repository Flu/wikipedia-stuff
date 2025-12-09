import re
import pyperclip

def remove_references(text):
    # Remove all <ref>...</ref> and <ref name=...>...</ref>
    text = re.sub(r'<ref[^>/]*?>.*?</ref>', '', text, flags=re.DOTALL | re.IGNORECASE)
    # Remove all self-closing <ref ... /> tags
    text = re.sub(r'<ref\b[^>]*?/>', '', text, flags=re.IGNORECASE)
    return text

def split_sentences(text):
    return re.split(r'(?<=\.)\s+', text)

def process_text(text, max_chars=1500):
    # Step 1: Clean the text
    clean_text = remove_references(text)

    # Step 2: Split into sentences
    sentences = split_sentences(clean_text)
    index = 0
    total_sentences = len(sentences)

    # Step 3: Iterate through sentence blocks
    while index < total_sentences:
        chunk = ""
        temp_index = index

        while temp_index < total_sentences:
            sentence = sentences[temp_index]
            temp_chunk = chunk + ("" if chunk == "" else " ") + sentence
            if len(temp_chunk) > max_chars:
                break
            chunk = temp_chunk
            temp_index += 1

        # Print and copy chunk
        chunk = chunk.strip()
        print("\n" + "=" * 40)
        print(chunk)
        pyperclip.copy(chunk)
        print("\n📋 Copied to clipboard.")
        input("\nPress Enter to continue...\n")

        index = temp_index

    print("\n✅ Done processing all text!")

if __name__ == "__main__":
    input_filename = "input.txt"
    try:
        with open(input_filename, "r", encoding="utf-8") as file:
            text = file.read()
        process_text(text)
    except FileNotFoundError:
        print(f"❌ File '{input_filename}' not found.")
