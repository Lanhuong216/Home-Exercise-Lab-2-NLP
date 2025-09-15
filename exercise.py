import os
import glob
import codecs
import sys
import re
from underthesea import word_tokenize

dataset_name = "VNTC_khoahoc"
path = ['./Test_Full/']  # Chỉ có Test_Full

folder_list = os.listdir(path[0])
print(f"Available categories: {folder_list}")

doc_num = 0
sentences_list = []
meta_data_list = []
max_files = 10  # Chỉ test với 10 file đầu tiên

for folder_name in folder_list:
    folder_path = path[0] + folder_name
    if folder_name[0] != ".":
        file_count = 0
        for file_name in glob.glob(os.path.join(folder_path, '*.txt')):
            if file_count >= max_files:
                break
            # Read the file content into f
            f = codecs.open(file_name, 'br')
            # Convert the data to UTF-16 format for Vietnamese text
            file_content = (f.read().decode("utf-16")).replace("\r\n", " ")
            sentences_list.append(file_content.strip())
            f.close()
            # Count the number of documents
            doc_num += 1
            file_count += 1
            print(f"Processed file {file_count}: {file_name}")
        if file_count >= max_files:
            break

# Write sentences_list to a file named dataset_name.txt
with open(f"{dataset_name}.txt", "w", encoding="utf-8") as output_file:
    for sentence in sentences_list:
        output_file.write(sentence + "\n")

# Check how many documents are in the corpus
print(f"Total number of documents in the corpus: {doc_num}")
print(f"Dataset written to: {dataset_name}.txt")