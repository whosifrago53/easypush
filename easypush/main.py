import subprocess
import sys
import os
import argparse


def run_command(command):
    """Utility function to run shell commands."""
    result = subprocess.run(command, shell=True, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"Error: {result.stderr.strip()}")
        sys.exit(result.returncode)
    return result.stdout.strip()


def quick_push():
    """Quick push for already-initialized repos: add all, commit, push."""
    if not os.path.isdir('.git'):
        print("Error: No Git repository found in the current directory.")
        print("Tip: Use 'easypush <repo_url>' to initialize and push a new repository.")
        sys.exit(1)

    run_command('git add .')
    run_command('git commit -m "Committed with easypush"')
    run_command('git push')
    print("Done! Changes pushed successfully.")


def push(repo_url, branch='main', commit_message="first commit via easypush"):
    """Initialize a new repo and push it to the given remote URL."""
    # Normalize URL: ensure it ends with .git
    if not repo_url.endswith('.git'):
        repo_url = repo_url + '.git'

    # Initialize the repository
    run_command('git init')

    # Stage everything
    run_command('git add .')

    # Commit with the provided message
    run_command(f'git commit -m "{commit_message}"')

    # Set the branch name
    run_command(f'git branch -M {branch}')

    # Add the remote origin
    run_command(f'git remote add origin {repo_url}')

    # Push to the specified branch
    run_command(f'git push -u origin {branch}')
    print(f"Done! Repository pushed to {repo_url} on branch '{branch}'.")


def main():
    parser = argparse.ArgumentParser(
        description="easypush — push to GitHub without the pain.",
        epilog="No URL? easypush will quick-push your existing repo. With a URL? It initializes and pushes from scratch."
    )
    parser.add_argument(
        'repo_url', nargs='?', default=None,
        help="The repository URL (e.g., https://github.com/user/repo or https://github.com/user/repo.git). "
             "Omit to quick-push an already-initialized repo."
    )
    parser.add_argument(
        '-b', '--branch', type=str, default='main',
        help="Branch name to push to (default: 'main')"
    )
    parser.add_argument(
        '-m', '--message', type=str, default="first commit via easypush",
        help="Commit message (default: 'first commit via easypush')"
    )

    args = parser.parse_args()

    if args.repo_url is None:
        quick_push()
    else:
        push(args.repo_url, branch=args.branch, commit_message=args.message)


if __name__ == '__main__':
    main()
