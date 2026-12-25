# Target roster

Verified 2026-08-03 against live pages. **Re-check each before use.** Three entries
below changed shape within a single session of research.

## 1. Repo metadata

Topic populations, measured 2026-08-03 via
`gh api "search/repositories?q=topic:NAME&per_page=1" --jq '.total_count'`:

| Topic | Repos | Topic | Repos |
|---|---|---|---|
| `ai-agents` | 64,447 | `claude-code-plugin` | 4,793 |
| `claude-code` | 55,229 | `agent-skill` | 2,635 |
| `prompt-engineering` | 14,888 | `gemini-cli` | 2,454 |
| `agent-skills` | 13,312 | `claude-code-skill` | 2,102 |
| `accessibility` | 11,973 | `codex-cli` | 2,096 |
| `claude-code-skills` | 1,358 | `agents-md` | 1,095 |
| `cursor-rules` | 424 | `output-style` | 15 |

Singular and plural are distinct topics. Budget is 20.

Social preview: Settings → General → Social preview, 1280×640, manual upload only.
No REST endpoint. README images do not affect `og:image`.

## 2. First-party marketplace

**Anthropic community marketplace.** Validate first:

```bash
claude plugin validate .
```

Submit at `platform.claude.com/plugins/submit` (Console form, works for individual
authors). The claude.ai form at `claude.ai/admin-settings/directory/submissions/plugins/new`
needs a Team or Enterprise org.

Three-step wizard. Step 1 is a consent checkbox accepting Anthropic's Software
Directory Terms — **the human ticks this**. Step 2 wants repo link, optional path,
homepage, name, description, and a required **example use cases** field that is not
visible until validation fires. Step 3 wants supported platforms (Claude Code /
Claude Cowork — check only what you tested), license, optional privacy policy, email.

Approved plugins are pinned to a commit SHA in `anthropics/claude-plugins-community`
and CI bumps the pin as you push. The public catalog syncs nightly. The separate
`claude-plugins-official` marketplace is curated at Anthropic's discretion with no
application process.

## 3. Auto-scraping registries — nothing to submit

- `claudemarketplaces.com` — crawls GitHub hourly for `.claude-plugin/marketplace.json`
- `skillsclaude.org` — crawls collection repos, grades on a five-level trust ladder

Commit a valid manifest and wait.

## 4. Manual directories

| Site | Needs | Notes |
|---|---|---|
| `platform.claude.com/plugins/submit` | login + terms tick | see above |
| `cursor.directory/plugins/new` | GitHub or Google OAuth | **Plugins only. The rules section is gone; `/rules` redirects to the homepage.** Scans the repo and prefills name/description from your manifest — overwrite the description, it will say the wrong harness. Publishes on submit. |
| `skillsdirectory.com/submit` | GitHub OAuth | Publishes **immediately**, no review. Runs a security scan and shows a letter grade publicly. Asks which `SKILL.md` when it finds several. No dispute route exists; the only channel is the comment box on your own listing. |
| `skills.pub/en/submit` | email + repo URL, no login | Parses all `SKILL.md` files and shows checkboxes — untick duplicates. Has a free-text notes field. Reviewed before publishing. |
| `claudeskills.club/submit` | repo URL + notes, no login | Reviewed; they run a security audit and open a PR. |
| `claudeskills.info/submit` | — | **Dead. Shows "Skill Submission Coming Soon."** Listed as live in search results and blog posts. It is not. |

## 5. Curated awesome lists

| List | Route | Gate |
|---|---|---|
| `hesreallyhim/awesome-claude-code` | GitHub issue form only, "Recommend a Resource" | **14 days of active development since first commit OR 100 stars.** Human-authored recommendations required. One submission at a time. No PRs, no CLI. 17 fixed categories; there is no Output Styles category. The last checkbox on the form is a trap that says leave it unchecked. |
| `ComposioHQ/awesome-claude-skills` | PR against `README.md` | Sections are alphabetized. Default branch is `master`, not `main`. Its linked `CONTRIBUTING.md` 404s; the README's five quick steps are the whole process. |
| `travisvn/awesome-claude-skills` | PR | 10-star minimum. **AI-assisted PRs closed on sight.** |
| `heilcheng/awesome-agent-skills` | PR | Six stated quality standards including `SKILL.md` under 500 lines. Entries carry no trailing period and no badge. |
| `RoggeOhta/awesome-codex-cli` | issue or PR | Entry format is `- [Name](link) - Description. ![GitHub stars badge]`. Descriptions must say why it is worth the reader's time. |
| `tairov/awesome-agents.md`, `danielrosehill/awesome-agents-md` | PR | For projects shipping an `AGENTS.md`. |

Check the default branch before opening a PR:

```bash
gh repo view OWNER/REPO --json defaultBranchRef --jq '.defaultBranchRef.name'
```

## Fork-and-PR sequence

```bash
gh repo fork OWNER/REPO --clone=false --remote=false
git clone --depth 1 https://github.com/YOU/REPO.git work && cd work
git checkout -b add-NAME
# edit README.md
git commit -am "Add NAME to SECTION"
git push -u origin add-NAME
gh pr create --repo OWNER/REPO --base DEFAULT_BRANCH --head YOU:add-NAME --title "..." --body "..."
```
