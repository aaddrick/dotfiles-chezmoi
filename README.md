# dotfiles-chezmoi

My personal Fedora/Nobara and macOS setup, managed with [chezmoi](https://www.chezmoi.io/) and [Bitwarden](https://bitwarden.com/). This is for future-me rebuilding a machine from scratch. Nothing here is meant to be reusable by anyone else.

`.chezmoiignore` decides what each OS gets. The Linux scripts also gate on `.chezmoi.osRelease.id` and no-op on distros other than `fedora` or `nobara`.

## The one command

Reinstall Nobara, log into KDE, connect to wifi once via the network applet, open a terminal, and run:

```bash
bash <(curl -fsSL https://raw.githubusercontent.com/aaddrick/dotfiles-chezmoi/main/bootstrap.sh)
```

That's the whole fresh-machine flow. Two interactive prompts along the way:

1. Your sudo password, once, so the bootstrap can write `/etc/sudoers.d/90-$USER-nopasswd`. Every sudo call after that is non-interactive.
2. Your Bitwarden master password, once, to unlock the vault.

## Machine roles

`chezmoi init` asks for a role once per machine. `homelab` (the default on `mimir` and `tanngrisnir`) skips desktop apps, LaTeX, language servers and all KDE config. `workstation` gets everything.

## macOS

The same command works on an Apple silicon Mac. It installs Homebrew and chezmoi, backs up any files it would replace, shows a diff, and asks before applying.

| | Linux | macOS |
|---|---|---|
| Packages | dnf, Flatpak and npm scripts | `Brewfile` |
| Desktop | KDE shortcuts, window, panel, Konsole and theme config | None |
| Shell | `.bashrc` + untracked `~/.bashrc.local`, `~/.bashenv.local` | `.zshrc` + untracked `~/.zshrc.local` |
| Secrets | Bitwarden | None applied |
| Commit signing | Always | Only if `~/.ssh/github_signing.pub` exists |
| Claude Code | Settings, plugins, status line, skills, agents, `CLAUDE.md` | Shared settings, status line and skills |
| Auto-push after `chezmoi edit` | Yes | No |

There is no macOS equivalent yet for the KDE shortcuts.
