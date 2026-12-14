# Will Arsenal win the league?

One-time setup (about 5 minutes):

1. Get a free API token: https://www.football-data.org/client/register
2. Create a public GitHub repo and push this folder to `main` (include the hidden `.github` folder).
3. Repo Settings > Secrets and variables > Actions > New repository secret:
   name `FOOTBALL_DATA_TOKEN`, value = your token.
4. Repo Settings > Pages > Source: **GitHub Actions**.
5. Actions tab > "Update and publish" > Run workflow.

After that it checks every 2 hours. GitHub emails you if a run fails.
Free-tier scores are delayed, and scheduled runs can start late.

Preview locally: `python3 -m http.server`, then open http://localhost:8000
