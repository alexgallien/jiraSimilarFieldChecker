# Jira Object Similarity Checker

This tool helps identify similar object names (custom fields, statuses, resolutions, etc.) in a Jira instance using the Jaccard similarity coefficient. It is useful for cleaning up duplicates or identifying near-duplicate configurations.

## Prerequisites

- Python 3
- [jira](https://pypi.org/project/jira/) library
- [textdistance](https://pypi.org/project/textdistance/) library

You can install the dependencies using pip:

```bash
pip install jira textdistance
```

## Usage

Run the script from the command line:

```bash
python similarity-checker.py <base url> <object type> <min similarity>
```

### Parameters

- `<base url>`: The URL of your Jira instance (e.g., `https://your-domain.atlassian.net` for Cloud or `https://jira.yourcompany.com` for Data Center).
- `<object type>`: The type of objects to check. Supported types:
    - **Custom fields**: `customfield`, `cf`, or `c`
    - **Statuses**: `status`, `statuses`, or `s`
    - **Resolutions**: `resolution`, `res`, or `r`
    - **Priorities**: `priority`, `priorities`, or `p`
    - **Issue Types**: `issuetype`, `type`, or `it`
    - **Issue Link Types**: `issuelink`, `issuelinks`, or `il`
- `<min similarity>`: A value between 0 and 1 representing the minimum Jaccard similarity threshold. `0.4` is a reasonable starting point.

### Authentication

The script will prompt you for:
- **Username**: Your username (DC) or Email (Cloud).
- **Password**: Your password (DC) or API Token (Cloud).

## Output

The script generates a semicolon-separated CSV file named `{object_type}_results_{timestamp}.csv` containing:
- Object 1
- Object 2
- Jaccard Similarity Value
