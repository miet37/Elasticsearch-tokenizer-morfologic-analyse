from datetime import datetime
from elasticsearch import Elasticsearch

dt_start = datetime.now()
print('Program started: ',dt_start)

# Elasticsearch client instance
es = Elasticsearch(hosts=["http://100.100.100.100:9200"], basic_auth=("xxx","yyy"))
print(es.info()['name'],'v:', es.info()['version']['number'])

# --- program analyse tokens from fields 
# name [whitespace tokenizer]
# and morfologic [standard + morfologic_token_filter]-------------------

alias_name = 'product'
field_name2 = 'morfologic'
field_name1 = 'name'

# test
sample_text = 'wanna biała narożna srebrna' 

tokens1 = es.indices.analyze(index=alias_name, field=field_name1, text=sample_text)
tokens2 = es.indices.analyze(index=alias_name, field=field_name2, text=sample_text)
print( [t['token'] for t in tokens1['tokens']] )
print( [t['token'] for t in tokens2['tokens']] )

# ---------------------------------------------------

# production
# tokens from search results

results = []
search_phrase = 'wanna biała narożna' 
search_body = {
        "query": {
            "match": {
                field_name1: search_phrase
            }
        },
        # Only retrieve the 'name' field in _source to keep the response light
        "_source": [field_name1]
    }

try:
    search_response = es.search(
        index=alias_name,
        body=search_body
    )
except Exception as e:
    print(f"Error during search: {e}")

# Search Results
hits = search_response.get('hits', {}).get('hits', [])
print([h['_source']['name'] for h in hits])

for h in hits:
    hn = h['_source']['name']
    
    tokens1 = es.indices.analyze(index=alias_name, field=field_name1, text=hn)
    tokens2 = es.indices.analyze(index=alias_name, field=field_name2, text=hn)
    print(hn)      
    print('Name', [t['token'] for t in tokens1['tokens']] )
    print('Morf', [t['token'] for t in tokens2['tokens']] )
    
# -- end --------------------------




