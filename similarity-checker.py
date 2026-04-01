""" Jira Object Similarity Checker

This script walks through all custom field, status, resolution, priority,
issue type, or issue link type names and calculates similarity based on 
the Jaccard similarity coefficient.

The output is a semicolon separated CSV of the matching object names and
their match percentage.

Usage: similarity-checker.py <base url> <object type> <min similarity>

Valid object types:
    * Custom fields ("customfield", "cf", "c")
    * Statuses ("status", "statuses", "s")
    * Resolutions ("resolution", "res", "r")
    * Priority ("priority", "priorities", "p")
    * Issue Type ("issuetype", "type", "it")
    * Issue Link Types ("issuelink", "issuelinks", "il")

Min similarity is a value between 0 and 1 representing the percent match
based on the Jaccard index value. 0.4 is a reasonable default.

Requires:
    * jira (https://pypi.org/project/jira/) 
    * textdistance https://pypi.org/project/textdistance/
"""

from datetime import datetime
from jira import JIRA
import getpass
import sys
import textdistance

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
        username = input('Username (DC) or Email (Cloud): ')
        password = getpass.getpass('Password (DC) or API Token (Cloud): ')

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
        filename = f"{objtype}_results_{current_date}.csv"

        end_result = open(filename,"a")
        end_result.write("Object 1;Object 2;Jaccard Value")
        for i in range(end-1): 
            obj1 = objnames[i]
            for j in range(i+1,end):
                obj2 = objnames[j]
                js = textdistance.jaccard(obj1, obj2)
                if js >= min_similarity:
                    strLine = str(obj1 + ";" + obj2 + ";" + str(js) + "\n")
                    end_result.write(strLine)
        end_result.close()
