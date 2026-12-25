---
name: distributing-agent-plugins
description: Use when a coding-agent plugin, skill, output style, subagent, or ruleset is built and needs users. Symptoms - a public repo with no GitHub topics, a working plugin nobody has installed, a maintainer asking "where do I submit this", a listing that appeared with a wrong grade or wrong tags.
---

# Distributing Agent Plugins

## Overview

Distribution is four surfaces, not one list: repo metadata, first-party marketplaces, auto-scraping registries, and human-curated lists. They have different latencies and different gates. Do them in that order, because the later ones read the earlier ones.

**Core principle: every directory's shape is stale the moment you write it down. Verify each target against the live site before you promise a plan around it.**

Full roster with URLs, auth walls, and entry formats: `targets.md`.

## Do this first (5 minutes, no gates)

GitHub topics are free reach and cost one command. Check real counts before picking, so you know which are surfaces and which are labels:

```bash
gh api "search/repositories?q=topic:claude-code&per_page=1" --jq '.total_count'
```

```bash
gh repo edit OWNER/REPO --add-topic claude-code --add-topic agent-skills \
  --homepage https://github.com/OWNER/REPO#readme
```

Limit is 20 topics. Include both singular and plural variants — `agent-skill` and `agent-skills` are separate topics with separate populations. A near-empty topic can still be right: it is the term your highest-intent searcher types.

**Social preview image.** GitHub takes `og:image` from Settings → General → Social preview. It does not read your README, and there is no REST endpoint, so `gh` cannot do it. Upload it by hand, 1280×640. Merging an image into the repo changes no link preview anywhere.

## Order of operations

1. **Repo metadata** — topics, homepage, social preview. No review, no gate.
2. **First-party marketplace** — validate locally first, then the vendor form. Longest review, so start it early.
3. **Auto-scraping registries** — nothing to submit. They crawl for `.claude-plugin/marketplace.json` and `SKILL.md`. Confirm the manifest is valid and committed, then leave them alone.
4. **Manual directories** — web forms, minutes each.
5. **Curated awesome lists** — PRs. Check eligibility gates BEFORE writing anything.

## Gates that stop you cold

| Gate | Where it shows up |
|---|---|
| Repo age or star minimum | Curated lists. One requires 14 days of commits since first commit OR 100 stars. Submitting early burns your one-at-a-time slot. |
| Human-authored only | Some lists close AI-assisted PRs on sight. Respect it. Do not launder generated copy through a voice pass — that is the exact thing the rule exists to stop. |
| Terms acceptance | Vendor marketplace forms. Binding agreement. The human ticks it. |
| OAuth sign-in | Most directory sites. The human signs in. |

Say up front which targets you cannot complete and why. A distribution plan that hides two auth walls is a plan the user discovers is wrong at the worst moment.

## Verify before you promise

Three failure modes, all real, all in one session:

- A site's docs said it accepted rules. The rules section no longer existed; only plugins.
- A "corrections path" URL cited from memory did not exist. The page stated no dispute process at all.
- A site listed everywhere as accepting submissions showed "Submission Coming Soon."

**Load the actual page before you put it in a plan.** Search results describe last quarter's site.

## Write the entry for the shelf it sits on

- **Do not gate the description on the narrowest audience.** If the project helps a specific group but works for everyone, leading with the group tells everyone else to skip it. Lead with what it does; let the origin follow.
- **Name the competing category and beat it.** Your entry sits beside ten similar ones. The sentence that separates you from them belongs in the description.
- **Credit prior work in the entry, not just the README.** Curated-list maintainers check sources. Unnamed provenance found later reads as repackaging.
- **Match each list's format exactly** — trailing period, star badge, byline. Copy a neighboring line and edit it.
- **Pick the section by precedent, not by name.** Read the section's actual entries and find the closest structural sibling. An accessibility-flavored project usually does not belong on an accessibility shelf; that shelf tells other browsers it is not for them.

## When a scanner grades you wrong

Automated security scanners pattern-match strings. Prose that *documents* a dangerous command to prevent it looks identical to prose that runs it.

**Before disputing, establish the scan scope.** Use the site's own file browser to see exactly which files were bundled. If a script elsewhere in the repo does the flagged thing and the scan covered the repo, the finding is correct and the dispute is wrong.

A dispute that lands: name the bundled files, quote the triggering line in full, volunteer every other string that could trip the same check, and state the one fact that would sink your own case. Then make the general argument — safety-oriented skills must name dangerous things, so this heuristic misfires on exactly the submissions the maintainer most wants ranked well.

## Common mistakes

| Mistake | Fix |
|---|---|
| Submitting a repo with two copies of `SKILL.md` | Scanners stop and ask which. Pick the canonical path and say so in the notes; a scanner that picks automatically may pick the mirror. |
| Reusing one description everywhere | Each surface has a different audience and length. A Claude Code description on a Cursor page is wrong. |
| Auto-filled fields left alone | Scrapers pull your manifest description verbatim, including the wrong harness name. Read every prefilled field. |
| Treating a merge as yours to do | PRs to third-party lists are the maintainer's call. Say so instead of promising a merge. |
| Claiming an untested platform | Marketplace forms ask which surfaces you support and say to test first. Check only what you tested. |
