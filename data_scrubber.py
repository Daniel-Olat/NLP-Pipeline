#Redacts all personal infomation in a given text file to avoid  privacy issues. The script will replace any personal information with asterisks or other placeholder text.
import spacy
nlp = spacy.load("en_core_web_lg")

def scrub(text):
    doc = nlp(text)
    redacted_text = []
    last_end = 0
    for ent in doc.ents:
        if ent.label_ == "PERSON":
            redacted_text.append(text[last_end:ent.start_char])
            redacted_text.append("[REDACTED]")
            last_end = ent.end_char
    redacted_text.append(text[last_end:])
    return "".join(redacted_text)
s = """
In 1950, Alan Turing published his famous article "Computing Machinery and Intelligence". In 1957, Noam Chomsky’s 
Syntactic Structures revolutionized Linguistics with 'universal grammar', a rule based system of syntactic structures.
"""

print(scrub(s))