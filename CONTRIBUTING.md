# Contributing

See the [README](README.md) to set up and run the project.

## For each task

1. Start from the latest `main`:

   ```bash
   git checkout main
   git pull
   ```

2. Create a branch for the task:

   ```bash
   git checkout -b feat/<area>-<short-name>
   ```

   Use `feat/` for new features, `fix/` for bug fixes, `chore/` for setup and tidying, and `eval/` for evaluation work.

3. Commit with a clear message in the Conventional Commits style, for example `feat(rules): add stalled check`.

4. Before opening a pull request, bring in the latest `main` and run the checks from the README:

   ```bash
   git pull origin main
   ```

5. Push your branch and open a pull request into `main`:

   ```bash
   git push -u origin <your-branch>
   ```

6. Ask for review. After one approval and green checks, use **Squash and merge**, then delete the branch.

## Pull requests

- One task per pull request, about 400 changed lines at most.
- Say what changed and why, how you tested it (paste output or a screenshot), and which contract in `docs/contracts/` it touches, if any.
- Never push straight to `main`.

## Rules

- No real people's data anywhere, including tests. Use made-up details.
- Never commit `.env` files, passwords or keys.
- Ask the team before adding a new dependency, and list it in [docs/allowed-dependencies.md](docs/allowed-dependencies.md) in the same pull request.
- Never edit a migration that's already on `main`. If your branch and `main` both added migrations, pull `main` and regenerate yours.