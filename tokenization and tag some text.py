def print_text(before, after): 
    print("Before:", before) 
    print("After:", after) 
    print("-" * 50) 
from nltk.tokenize import word_tokenize 
sample_text = "this is a text ready to tokenize" 
tokens = word_tokenize(sample_text) 
print_text(sample_text, tokens) 
 
from nltk.tokenize import TweetTokenizer 
tweet_tokenizer = TweetTokenizer() 
sample_text = "This is a tweet @jack #NLP" 
tokens = tweet_tokenizer.tokenize(sample_text) 
print_text(sample_text, tokens) 
 
from nltk.tokenize import sent_tokenize 
sample_text = "This is a sentence. This is another one!\nAnd this is the last one." 
sentences = sent_tokenize(sample_text) 
print_text(sample_text, sentences) 
 
import nltk 
from nltk.corpus import stopwords 
nltk.download("stopwords") 
stopwords_ = set(stopwords.words("english")) 
sample_text = "this is a sample text" 
tokens = sample_text.split() 
clean_tokens = [t for t in tokens if t not in stopwords_] 
clean_text = " ".join(clean_tokens) 
print_text(sample_text, clean_text) 
 
import spacy
nlp = spacy.load("en_core_web_sm") 
sample_text = "this is a text ready to tokenize" 
doc = nlp(sample_text) 
tokens = [token.text for token in doc] 
print_text(sample_text, tokens) 
 
sample_text = "This is a sentence. This is another one!\nAnd this is the last one." 
doc = nlp(sample_text) 
sentences = [sentence.text for sentence in doc.sents] 
print_text(sample_text, sentences) 