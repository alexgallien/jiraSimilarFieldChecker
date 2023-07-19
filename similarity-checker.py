""" Jira Object Similarity Checker

This script walks through all custom field, status, or resolution names
and calculates similarity based on the Jaccard similarity coefficient.

Usage: similarity-checker.py <object type> <min similarity>

Valid object types:
    * Custom fields ("customfield", "cf", "c")
    * Statuses ("status", "statuses", "s")
    * Resolutions ("resolution", "res", "r")

Min similarity is a value between 0 and 1 representing the percent match
based on the Jaccard index value. 0.3 is a reasonable default.

Requires:
    * requests (https://pypi.org/project/requests/)
    * jira (https://pypi.org/project/jira/)
"""

import difflib
from jira import JIRA
import sys
import getpass

# Should this be an arg too?
baseurl = "https://instenv-130337-tfhp.instenv.internal.atlassian.com/"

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

def get_fields():
    field_names = []
    all_fields = jira.fields()
    for field in all_fields:
        if(field.get('custom') == True):
            field_names.append(field.get('name'))
    return field_names

def get_statuses():
    status_names = []
    all_statuses = jira.statuses()
    for status in all_statuses:
        status_names.append(status.name)
    return status_names

def get_resolutions():
    resolution_names = []
    all_resolutions = jira.resolutions()
    for resolution in all_resolutions:
        resolution_names.append(resolution.name)
    return resolution_names

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print('Usage: similarity-checker.py <object type> <min similarity>')
    else:
        username = input('Username: ')
        password = getpass.getpass('Password: ')

        jira = JIRA(
        server=baseurl,
        basic_auth=(username, password)
        )

        min_similatiry = float(sys.argv[2])

        objnames = []
        if sys.argv[1] in ["customfield", "cf", "c"]:
            objnames = get_fields()
        elif sys.argv[1] in ["status", "statuses", "s"]:
            objnames = get_statuses()
        elif sys.argv[1] in ["resolution", "res", "r"]:
            objnames = get_resolutions()
        else:
            print('Invalid object name. Valid object names: "customfield", "cf", "c", "status", "statuses", "s", "resolution", "res", "r"')
            exit()

        end = len(objnames)

        end_result = open("status_results.txt","a")

        for i in range(end-1): 
            obj1 = objnames[i]
            for j in range(i+1,end):
                obj2 = objnames[j]
                js = jaccard_similarity(obj1, obj2)
                if js >= min_similatiry:
                    strLine = str(obj1 + ";" + obj2 + ";" + str(js) + "\n")
                    print(strLine)
                    end_result.write(strLine)
        end_result.close()
