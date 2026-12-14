import pandas as pd
import spacy
import scispacy
import en_core_sci_sm
import en_core_sci_md
import en_ner_bc5cdr_md
from spacy import displacy
from spacy.matcher import Matcher

# 1. Load data, pick one transcription
df = pd.read_csv('mtsamples.csv')
text = df.loc[10, 'transcription']

# 2. Small model: generic ENTITY labels
nlp_sm = en_core_sci_sm.load()
displacy.render(nlp_sm(text), style='ent', jupyter=True)

# 3. Medium model: bigger vocab + word vectors
nlp_md = en_core_sci_md.load()
displacy.render(nlp_md(text), style='ent', jupyter=True)

# 4. BC5CDR model: DISEASE and CHEMICAL
nlp_bc = en_ner_bc5cdr_md.load()
doc = nlp_bc(text)
displacy.render(doc, style='ent', jupyter=True)
print('TEXT | START | END | LABEL')
for ent in doc.ents:
    print(ent.text, ent.start_char, ent.end_char, ent.label_)

# 5. Rule-based matcher: drug -> number -> unit
matcher = Matcher(nlp_bc.vocab)
pattern = [{'ENT_TYPE': 'CHEMICAL'}, {'LIKE_NUM': True}, {'IS_ASCII': True}]
matcher.add('DRUG_DOSE', [pattern])

# 6. Run it over 100 random transcriptions
df = df.dropna(subset=['transcription'])
subset = df.sample(n=100, replace=False, random_state=42)
for transcription in subset['transcription']:
    doc = nlp_bc(transcription)
    for match_id, start, end in matcher(doc):
        print(doc[start:end].text, '|', nlp_bc.vocab.strings[match_id])
