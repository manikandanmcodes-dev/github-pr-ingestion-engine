from backend.github.client import github_client

repo = github_client.get_repo("manikandanmcodes-dev/reviewflow-ai")

pull_requests = repo.get_pulls(state="open")

for pr in pull_requests:
    print("\n========================")
    print("PR Title:", pr.title)
    print("PR Number:", pr.number)
    print("Author:", pr.user.login)

    print("\nChanged Files:")

    files = pr.get_files()

    for file in files:
        print(f"\nFile: {file.filename}")
        print("Status:", file.status)
        print("Additions:", file.additions)
        print("Deletions:", file.deletions)

        print("\nPatch:")
        print(file.patch)

    print("========================")