""" Jira Object Similarity Checker

This script walks through all custom field, status, or resolution names
and calculates similarity based on the Jaccard similarity coefficient.

The output is a semicolon separated CSV of the matching object names and
their match percentage.

Usage: similarity-checker.py <base url> <object type> <min similarity>

Valid object types:
    * Custom fields ("customfield", "cf", "c")
    * Statuses ("status", "statuses", "s")
    * Resolutions ("resolution", "res", "r")

Min similarity is a value between 0 and 1 representing the percent match
based on the Jaccard index value. 0.3 is a reasonable default.

Requires:
    * requests (https://pypi.org/project/requests/)
    * jira (https://pypi.org/project/jira/)

TODO:
    * Issue Links (inward/outward)
    * Cloud version
"""

from datetime import datetime
from jira import JIRA
import difflib
import getpass
import sys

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

def get_priorities():
    priority_names = []
    all_priorities = jira.priorities()
    for priority in all_priorities:
        priority_names.append(priority.name)
    return priority_names

def get_issuetypes():
    issuetypes_names = []
    all_issuetypes = jira.issue_types()
    for issuetypes in all_issuetypes:
        issuetypes_names.append(issuetypes.name)
    return issuetypes_names

def get_issuelinks():
    issuelinks_names = []
    all_issuelinks = jira.issue_link_types()
    for issuelinks in all_issuelinks:
        issuelinks_names.append(issuelinks.name)
    return issuelinks_names

if __name__ == '__main__':
    if len(sys.argv) < 3:
        print('Usage: similarity-checker.py <base url> <object type> <min similarity>')
    else:
        username = input('Username: ')
        password = getpass.getpass('Password: ')

        baseurl = sys.argv[1]

        jira = JIRA(
        server=baseurl,
        basic_auth=(username, password)
        )

        min_similarity = float(sys.argv[3])

        objnames = []
        objtype = ''
        if sys.argv[2] in ["customfield", "cf", "c"]:
            objnames = get_fields()
            objtype = "customfield"
        elif sys.argv[2] in ["status", "statuses", "s"]:
            objnames = get_statuses()
            objtype = "statuses"
        elif sys.argv[2] in ["resolution", "res", "r"]:
            objnames = get_resolutions()
            objtype = "resolutions"
        elif sys.argv[2] in ["priority", "priorities", "p"]:
            objnames = get_priorities()
            objtype = "priorities"
        elif sys.argv[2] in ["issuetype", "type", "it"]:
            objnames = get_issuetypes()
            objtype = "issuetypes"
        elif sys.argv[2] in ["issuelink", "issuelinks" "links", "il"]:
            objnames = get_issuelinks()
            objtype = "issuelinks"
        else:
            print('Invalid object name. Valid object names: "customfield", "cf", "c", "status", "statuses", "s", "resolution", "res", "r"')
            exit()

        print(objnames)
        end = len(objnames)

        current_date = datetime.today().strftime('%Y-%m-%d-%H-%M-%S')
        filename = f"{objtype}_results_{current_date}.txt"

        end_result = open(filename,"a")

        for i in range(end-1): 
            obj1 = objnames[i]
            for j in range(i+1,end):
                obj2 = objnames[j]
                js = jaccard_similarity(obj1, obj2)
                if js >= min_similarity:
                    strLine = str(obj1 + ";" + obj2 + ";" + str(js) + "\n")
                    end_result.write(strLine)
        end_result.close()
