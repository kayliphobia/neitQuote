import nltk
from nltk import word_tokenize, sent_tokenize
from nltk import pos_tag,ne_chunk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer


quote = "God is dead. God remains dead. And we have killed him. \
        How shall we comfort ourselves, the murderers of all murderers? \
        What was holiest and mightiest of all that the world has yet \
        owned has bled to death under our knives: who will wipe this \
        blood off us? What water is there for us to clean ourselves? \
        What festivals of atonement, what sacred games shall we have \
        to invent? Is not the greatness of this deed too great for us? \
        Must we ourselves not become gods simply to appear worthy of it?"

words = word_tokenize(quote) 
# print(words)


stop_words = set(stopwords.words("english"))
filtered_list = [
    word for word in words if word.casefold() not in stop_words
]
# print(filtered_list)

lemmatizer = WordNetLemmatizer()
lemmatized_words = [lemmatizer.lemmatize(word) for word in filtered_list]
print(lemmatized_words)

tags = tokens_tag = pos_tag(lemmatized_words)
entities = ne_chunk(tags)
print(entities)

