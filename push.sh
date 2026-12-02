git push "https://x-access-token:${GITHUB_PERSONAL}@$(git remote get-url origin | sd '^https://' '')" main
