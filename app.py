from sklearn.pipeline import make_pipeline
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

def predict(text):
    model=make_pipeline(CountVectorizer(),MultinomialNB())
    model.fit(['love this great product','excellent wonderful experience','happy and satisfied','amazing good service','hate this terrible product','awful bad experience','sad and disappointed','poor horrible service'],['positive']*4+['negative']*4)
    return model.predict([text])[0]

if __name__=='__main__':
    print(predict(input('Review: ')))
