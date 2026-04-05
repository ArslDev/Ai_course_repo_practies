import re
import string
from collections import Counter
import matplotlib.pyplot as plt
from wordcloud import WordCloud
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize, sent_tokenize
import nltk

nltk.download('punkt_tab')
nltk.download('stopwords')

# ----------- READ FILE -----------
with open("assigment_folder/chat_sample.csv", "r", encoding="utf-8") as f:
    text = f.read()

# ----------- CLEAN TEXT -----------
text_clean = text.lower()
text_clean = re.sub(r'\d+', '', text_clean)  # remove numbers
text_clean = text_clean.translate(str.maketrans('', '', string.punctuation))

# ----------- TOKENIZE -----------
words = word_tokenize(text_clean)

# ----------- REMOVE STOPWORDS -----------
stop_words = set(stopwords.words('english'))
filtered_words = [w for w in words if w not in stop_words]

# ----------- FIRST 30 WORDS -----------
print("First 30 filtered words:")
print(filtered_words[:30])

# ----------- TOP 10 WORDS -----------
word_freq = Counter(filtered_words)
top_10 = word_freq.most_common(10)

print("\nTop 10 words:")
for word, count in top_10:
    print(word, count)

# ----------- BAR CHART -----------
words_list = [w for w, c in top_10]
counts = [c for w, c in top_10]

plt.bar(words_list, counts)
plt.title("Top 10 Words")
plt.savefig("chat_top_words.png")
plt.close()

# ----------- Q2 -----------
before = Counter(words)
after = Counter(filtered_words)

print("\nBefore Stopwords (Top 5):", before.most_common(5))
print("After Stopwords (Top 5):", after.most_common(5))

# ----------- Q3 -----------
sentences = sent_tokenize(text)

sentence_lengths = [(s, len(word_tokenize(s))) for s in sentences]

max_sentence = max(sentence_lengths, key=lambda x: x[1])
min_sentence = min(sentence_lengths, key=lambda x: x[1])

print("\nLongest Sentence:", max_sentence)
print("Shortest Sentence:", min_sentence)

# ----------- Q4 -----------
hello_count = filtered_words.count("hello")
thank_count = filtered_words.count("thank")
bye_count = filtered_words.count("bye")

print("\nhello:", hello_count)
print("thank:", thank_count)
print("bye:", bye_count)

# Greeting rule
greetings = [s for s in sentences if "hello" in s.lower()]
print("Total Greeting Messages:", len(greetings))

# ----------- Q5 -----------

# Horizontal bar chart
plt.barh(words_list, counts)
plt.savefig("chat_bar.png")
plt.close()

# Pie chart
top5 = word_freq.most_common(5)
labels = [w for w, c in top5]
sizes = [c for w, c in top5]

plt.pie(sizes, labels=labels, autopct='%1.1f%%')
plt.savefig("chat_pie.png")
plt.close()

# Word Cloud
wc = WordCloud(width=800, height=400).generate(" ".join(filtered_words))
wc.to_file("chat_wordcloud.png")