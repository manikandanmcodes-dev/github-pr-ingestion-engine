import json

from backend.github.client import github_client


def extract_pull_requests(repo_name):

    try:
        repo = github_client.get_repo(repo_name)

    except Exception as error:
        print("GitHub Error:", error)
        return []

    pull_requests = repo.get_pulls(state="open")

    all_pr_data = []

    for pr in pull_requests:

        pr_data = {
            "title": pr.title,
            "number": pr.number,
            "author": pr.user.login,
            "state": pr.state,
            "files": []
        }

        files = pr.get_files()

        for file in files:

            file_data = {
                "filename": file.filename,
                "status": file.status,
                "additions": file.additions,
                "deletions": file.deletions,
                "patch": file.patch
            }

            pr_data["files"].append(file_data)

        all_pr_data.append(pr_data)

    return all_pr_data


data = extract_pull_requests("manikandanmcodes-dev/reviewflow-ai")

print(json.dumps(data, indent=4))