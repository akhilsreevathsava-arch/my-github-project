# Task 8: Git hooks

The versioned hooks are in .githooks. To enable them in a practice clone only, run:

    git config --local core.hooksPath .githooks
    chmod +x .githooks/pre-commit .githooks/commit-msg

The pre-commit check rejects added Python debug statements; the commit-msg hook requires at least 10 characters on the first line. These are intentionally simple lab rules (print() may be appropriate for real CLI applications). Restore normal hooks using git config --local --unset core.hooksPath.

On a self-hosted bare Git server, a post-receive hook can trigger tests, builds, or deployments after a push. GitHub Actions and webhooks provide similar automation in GitHub-hosted repositories.
