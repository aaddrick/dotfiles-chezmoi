# macOS packages. Applied by run_onchange_before_20-brew-bundle.sh.tmpl whenever
# this file changes. Nothing is ever uninstalled or upgraded by it.

# --- Shared with the Fedora/Nobara package list ------------------------------
brew "age"
brew "bats-core"
brew "bitwarden-cli"
brew "chezmoi"
brew "difftastic"
brew "fastfetch"
brew "fzf"
brew "gh"
brew "jq"
brew "neovim"
brew "shellcheck"
brew "tree"
brew "zoxide"

# --- Already in use on the Mac -----------------------------------------------
# Shell / dev
brew "atuin"
brew "cmake"
brew "d2"
brew "flock"
brew "go"
brew "mas"
brew "ninja"
brew "node@24", link: :overwrite  # bitwarden-cli pulls in node, which writes npm files that block a plain link
brew "podman"
brew "uv"

# Cloud
brew "awscli"
cask "azure-cli"
cask "gcloud-cli"

# AI
brew "hf"
brew "llama.cpp"
cask "anthropics/tap/ant", trusted: true

# Media / documents (tectonic stands in for the texlive stack)
brew "ffmpeg"
brew "gifsicle"
brew "gifski"
brew "librsvg"
brew "poppler"
brew "tectonic"

# Android (screen mirroring)
brew "scrcpy"
cask "android-platform-tools"

# Binaries / disk images
brew "binutils"
brew "e2fsprogs"
brew "mtools"
brew "radare2"

# Apps
cask "blender"
cask "curseforge"
cask "font-inter"
cask "font-roboto-mono"
cask "google-chrome"
cask "google-drive"
cask "granola"
cask "localsend"
cask "minecraft"
cask "moonlight"
cask "obsidian"
cask "orbstack"
cask "signal"
cask "steam"
cask "the-unarchiver"

# --- On Nobara but not on the Mac; uncomment to add ---------------------------
# cask "visual-studio-code"
# cask "discord"
# cask "temurin@17"
# brew "imagemagick"
# brew "php"
# brew "ruby"
# brew "postgresql@17"
# brew "mariadb"
# brew "bash-language-server"
# brew "typescript-language-server"
# brew "yaml-language-server"
# brew "firebase-cli"

# Claude, Slack and Zoom were installed outside Homebrew, so they are not listed:
# `brew bundle` would fail on the existing apps.
