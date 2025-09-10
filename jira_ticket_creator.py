import os
from jira import JIRA

# Read credentials from environment variables
jira_server ="https://balamuruganvasudevan.atlassian.net/"
jira_user = "balamuruganvasudevan57@gmail.com"
jira_token = "ATATT3xFfGF01tvjTTieopz5TFawkNTU5W_N9-ee7FfF0FX4f_7Mv8ic168fCR5X8BpIhWrhevpjVc7w8Zy-Zkr-uiJvyM4ZU5wR4jcWi9cRY4k4hyr_CM7Wzux_pyHJN8g8fS3OSEJoL9vB_zSWhmay600pW663rKsE6zcvVEjcDTpUeAhLb1k=E61A1E99" 

if not jira_server or not jira_user or not jira_token:
    raise ValueError("Missing Jira credentials. Please check your environment variables.")

# Connect to Jira
jira = JIRA(server=jira_server, basic_auth=(jira_user, jira_token))

# Example ticket creation
issue_dict = {
    "project": {"key": "TEST"},  # Replace TEST with your project key
    "summary": "Automated issue from Python",
    "description": "This issue was created using Jira API + Python",
    "issuetype": {"name": "Task"},  # Could be Bug, Story, Epic etc.
}

new_issue = jira.create_issue(fields=issue_dict)
print(f"Issue created successfully: {new_issue.key}")
