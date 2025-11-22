# In this lecture, we’ll create embeddings for our video chunks.

import requests
import os
import json
import pandas as pd
import numpy as np
import joblib

from sklearn.metrics.pairwise import cosine_similarity

def create_embedding(text_list):
    r = requests.post("http://localhost:11434/api/embed", json={
        "model": "bge-m3",
        "input": text_list
    })
    
    embedding = r.json()['embeddings']
    return embedding


jsons = os.listdir("newjsons")
# print (jsons)
my_dicts = []
chunk_id = 0


for json_file in jsons:
    with open (f"newjsons/{json_file}")as f:
        content = json.load(f)  # ye progrma run karne de pahe mujhe josns file mai 1 se le kar 9 tak ke digit ko 01 se 09 ish tarha se likhna ho gya lakin abhi mere sief 10 se 14 tak hi load hua h
    print(f"Creating Embeddings for {json_file}")
    embeddings = create_embedding([c['text']for c in content['chunks']])
    

    for i , chunk in enumerate(content['chunks']):
        chunk['chunk_id'] = chunk_id
        chunk['embedding'] = embeddings[i]
        chunk_id += 1
        
        my_dicts.append(chunk)
    # break # agar mene break ko hata diya tu ye pure jsons file print kar le gya 


# print(my_dicts)  


df= pd.DataFrame.from_records(my_dicts) #print(df)
# save this dataframe 
joblib.dump(df,'embeddings.joblib')


