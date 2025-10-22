import PyPDF2
import re
from sumy.parsers.plaintext import PlaintextParser
from sumy.nlp.tokenizers import Tokenizer
from sumy.summarizers.lex_rank import LexRankSummarizer
from fastapi import FastAPI

app = FastAPI()
analyze_it=0
@app.get("/")
def read_root():
    return {"message": "FastAPI is working!"}

#file_path = "Enterprise_resource_planning.pdf"
file_path = "Business Process Management.pdf"
# Read the PDF in binary mode
with open(file_path, 'rb') as file:
    pdf_reader = PyPDF2.PdfReader(file)
    text = ''

    # Extract text from each page
    for page_num in range(len(pdf_reader.pages)):
        page = pdf_reader.pages[page_num]
        text_thispage = page.extract_text()
        if analyze_it == 1:
            print("Text in page ", page_num, ":", text_thispage, "\n\n\n")
        text += text_thispage

# Parse the extracted text
parser = PlaintextParser.from_string(text, Tokenizer("english"))
summarizer = LexRankSummarizer()

# Customize your summary's length
summary = summarizer(parser.document, sentences_count=5)

# Output the summary
for sentence in summary:
    print(sentence)
# Function to clean special characters
def clean_summary(text):
    # If the text is a sequence (tuple, list), ensure all elements are strings before joining
    if isinstance(text, (tuple, list)):
        text = " ".join(str(item) for item in text)  # Convert each item to string if it's not already
    # Remove special characters using regular expression
    cleaned_text = re.sub(r'[^\w\s,.()-]', '', text)  # Keeps alphanumeric, spaces, and a few common symbols
    return cleaned_text

@app.get("/summary")
def display():
    cleaned_summary = clean_summary(summary)
    return {"summary": cleaned_summary}


