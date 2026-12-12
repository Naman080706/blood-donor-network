# Repository and board setup

1. Create an empty GitHub repository named `blood-donor-network`.
2. In this folder, push the skeleton to main:

        git init -b main
        git add README.md SETUP.md src tests .github docs/*/.gitkeep
        git commit -m "chore: set up repository structure"
        git remote add origin <your-repository-url>
        git push -u origin main

3. Fill in your repository link, then add Experiment 1 on a branch:

        git switch -c feature/exp1-process-model
        git add docs README.md
        git commit -m "docs(exp1): add process model report, matrix and backlog"
        git push -u origin feature/exp1-process-model

4. Open a pull request, review it and merge it. Protect `main` in the repository settings.
5. Tag the final state:

        git switch main && git pull
        git tag exp1-final && git push origin exp1-final

6. Create a GitHub Projects board with columns Backlog, Sprint, In progress, Review, Done.
7. Add the 12 stories from `docs/exp1-backlog.csv` to Backlog, and assign yourself.
