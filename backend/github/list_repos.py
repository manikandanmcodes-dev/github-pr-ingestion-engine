from backend.github.client import github_client

user = github_client.get_user()

repos = user.get_repos()

for repo in repos:
    print(repo.full_name)