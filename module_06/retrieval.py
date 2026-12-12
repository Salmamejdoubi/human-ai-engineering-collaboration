import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class KnowledgeRetriever:
    def __init__(self, corpus):
        self.corpus=corpus.reset_index(drop=True).copy()
        self.vectorizer=TfidfVectorizer(ngram_range=(1,2),stop_words='english',sublinear_tf=True)
        self.matrix=self.vectorizer.fit_transform(self.corpus.title+' '+self.corpus.text)
    def retrieve(self, query, policy='Governed', k=3):
        scores=cosine_similarity(self.vectorizer.transform([query]),self.matrix).ravel()
        df=self.corpus.assign(score=scores)
        if policy=='Documentation only': df=df[df.source=='Technical guide']
        if policy=='Governed': df=df[df.status=='current']
        df=df[df.score>0].sort_values(['score','doc_id'],ascending=[False,True])
        if policy in ['Multi-source','Governed']:
            # One result per source first, then fill remaining budget globally.
            first=df.drop_duplicates('source').head(k)
            df=pd.concat([first,df[~df.doc_id.isin(first.doc_id)]],ignore_index=True)
        return df.head(k).copy()
    def answer(self, query, k=3, threshold=.12):
        hits=self.retrieve(query,'Governed',k)
        if hits.empty or hits.score.max()<threshold:
            return {'status':'abstain','evidence':[],'message':'Insufficient matching evidence; consult a qualified engineer.'}
        hits=hits[hits.score>=threshold]
        return {'status':'pending human validation','evidence':hits[['doc_id','source','title','text','score']].to_dict('records'),'message':'Extractive evidence only. Verify scope, applicability and current revision before use.'}
