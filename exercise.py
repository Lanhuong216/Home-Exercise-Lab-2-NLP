import os
import glob
import codecs
import sys
import re
from underthesea import word_tokenize

def clean_str(string):
    """
    Clean text to retain only Vietnamese characters, numbers, and basic punctuation
    """
    # Define allowed characters: Vietnamese letters, numbers, and basic punctuation
    allowed_chars = set("aAàÀảẢãÃáÁạẠăĂằẰẳẲẵẴắẮặẶâÂầẦẩẨẫẪấẤậẬbBcCdDđĐeEèÈẻẺẽẼéÉẹẸêÊềỀểỂễỄếẾệỆfFgGhHiIìÌỉỈĩĨíÍịỊjJkKlLmMnNoOòÒỏỎõÕóÓọỌôÔồỒổỔỗỖốỐộỘơƠờỜởỞỡỠớỚợỢpPqQrRsStTuUùÙủỦũŨúÚụỤưƯừỪửỬữỮứỨựỰvVwWxXyYỳỲỷỶỹỸýÝỵỴzZ0123456789(),!?'\"")
    
    # Filter out characters not in allowed set
    cleaned = ''.join(char for char in string if char in allowed_chars)
    
    # Trim whitespace
    cleaned = cleaned.strip()
    
    return cleaned

def text_lowercase(string):
    """
    Convert text to lowercase
    """
    return string.lower()

def tokenize(strings):
    """
    Tokenize words using underthesea word_tokenize function
    """
    return word_tokenize(strings, format="text")

def remove_stopwords(strings):
    """
    Remove stop words from text using Vietnamese stop words list
    """
    # Load Vietnamese stop words
    with open('vietnamese-stopwords.txt', 'r', encoding='utf-8') as f:
        stop_words = set(line.strip() for line in f)
    
    # Split the tokenized text into words
    words = strings.split()
    
    # Filter out stop words
    doc_words = [word for word in words if word.lower() not in stop_words]
    
    return ' '.join(doc_words)

def text_preprocessing(strings):
    """
    Complete text preprocessing pipeline:
    1. Clean text (remove unwanted characters)
    2. Convert to lowercase
    3. Tokenize words
    4. Remove stop words
    """
    # Step 1: Clean text
    cleaned = clean_str(strings)
    
    # Step 2: Convert to lowercase
    lowercase = text_lowercase(cleaned)
    
    # Step 3: Tokenize words
    tokenized = tokenize(lowercase)
    
    # Step 4: Remove stop words
    processed = remove_stopwords(tokenized)
    
    return processed

dataset_name = "VNTC_khoahoc"
path = ['./Train_Full/', './Test_Full/']

folder_list = [os.listdir(path[0]), os.listdir(path[1])]
if folder_list[0] == folder_list[1]:
    print("train labels = test labels")
else:
    print("train labels differ from test labels")

doc_num = 0
sentences_list = []
meta_data_list = []
for i in range(2):
    for folder_name in folder_list[i]:
        folder_path = path[i] + folder_name
        if folder_name[0] != ".":
            for file_name in glob.glob(os.path.join(folder_path, '*.txt')):
                # Read the file content into f
                f = codecs.open(file_name, 'br')
                # Convert the data to UTF-16 format for Vietnamese text
                file_content = (f.read().decode("utf-16")).replace("\r\n", " ")
                sentences_list.append(file_content.strip())
                f.close
                # Count the number of documents
                doc_num += 1

# Write sentences_list to a file named dataset_name.txt
with open(f"{dataset_name}.txt", "w", encoding="utf-8") as output_file:
    for sentence in sentences_list:
        output_file.write(sentence + "\n")

# Check how many documents are in the corpus
print(f"Total number of documents in the corpus: {doc_num}")
print(f"Dataset written to: {dataset_name}.txt")

# Perform preprocessing on the corpus
clean_docs = []
for doc_content in sentences_list:
    temp1 = text_preprocessing(doc_content)
    clean_docs.append(temp1)

print("\nlength of clean_docs = ", len(clean_docs))
print('clean_docs[0]:\n' + clean_docs[0])

# Save preprocessed data to file
clean_filename = dataset_name + '.clean.txt'
with open(clean_filename, 'w', encoding='utf-8') as output_file:
    for doc in clean_docs:
        output_file.write(doc + '\n')

print(f"\nPreprocessed data saved to: {clean_filename}")