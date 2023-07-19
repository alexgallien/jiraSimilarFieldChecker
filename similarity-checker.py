# Make this use the api
# Custom Fields, Statuses, Resloutions
# Args for min similarity, type of search (field/status/resolution)

import difflib

min_similatiry = 0.2

def jaccard_similarity(doc1, doc2): 
    
    # List the unique words in a document
    words_doc1 = set(doc1.lower().split()) 
    words_doc2 = set(doc2.lower().split())
    
    # Find the intersection of words list of doc1 & doc2
    intersection = words_doc1.intersection(words_doc2)

    # Find the union of words list of doc1 & doc2
    union = words_doc1.union(words_doc2)
        
    # Calculate Jaccard similarity score 
    # using length of intersection set divided by length of union set
    return round(float(len(intersection)) / len(union), 2)

objnames= [
"Operational Evaluation",
"Shipped",
"Queued for Dev Approval"
]

end = len(objnames)
end_result = open("status_results.txt","a")

for i in range(end-1): 
    obj1 = objnames[i]
    for j in range(i+1,end):
        obj2 = objnames[j]
        js = jaccard_similarity(obj1, obj2)
        if js >= min_similatiry:
            strLine = str(obj1 + ";" + obj2 + ";" + str(js) + "\n")
            #print(strLine)
            end_result.write(strLine)
end_result.close()