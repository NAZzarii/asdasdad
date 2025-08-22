from collections import Counter
import re

# import os

# lines = []
# for i in range(3):
#     line = input(f"Введіть рядок {i+1}: ")
#     lines.append(line)

# with open("data.txt", "w") as f:
#     for line in lines:
#         f.write(line + "\n")


# if os.path.exists("data.txt"):
#     print("Файл data.txt існує.")
#     with open("data.txt", "r") as f:
#         lines = f.readlines()
#         for i in range(1, len(lines), 2):
#             print(lines[i].strip())
# else:
#     print("Файл data.txt не існує.")


# with open("data.txt", "r") as infile:  
#     lines = infile.readlines()         

# filtered_lines = [line for line in lines if "Python" in line] 

# with open("filtered.txt", "w") as outfile: 
#     outfile.writelines(filtered_lines)     


# filename = input("Введіть ім'я файлу для очищення: ")  

# with open(filename, "r") as infile:       
#     content = infile.read()               
# cleaned_content = ''.join([c for c in content if not c.isdigit()]) 

# with open("cleaned.txt", "w") as outfile: 
#     outfile.write(cleaned_content)    
# 
# 


# with open("log.txt", "r", encoding="utf-8") as f:
#     text = f.read().lower()
#     words = re.findall(r'\w+', text)
#     counter = Counter(words)
#     most_common = counter.most_common(10)

# with open("word_stats.txt", "w", encoding="utf-8") as f:
#     for word, freq in most_common:
#         f.write(f"{word}: {freq}\n")


with open("data.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()

with open("reversed.txt", "w", encoding="utf-8") as f:
    for line in reversed(lines):
        f.write(line)   