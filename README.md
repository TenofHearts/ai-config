# AI agent configuration

## Codex

Copy the [Codex template](codex/dotfiles.config.toml) to
`~/.codex/dotfiles.config.toml` and select the `dotfiles` profile when launching
Codex. Use a regular file so Codex saves model choices and project trust to the
local copy.

## OpenCode

Set `OPENCODE_CONFIG_CONTENT` to the contents of the
[OpenCode configuration](opencode/dotfiles.config.json) when launching OpenCode.
Place [personal-instructions.md](opencode/personal-instructions.md) and
[cli.json](opencode/cli.json) in `~/.config/opencode/` to load the referenced
instructions and terminal settings.

Keep the gateway key in `~/.config/opencode/thirdparty.key`, outside Git. Restrict
access with `chmod 600 ~/.config/opencode/thirdparty.key`. The configured gateway
uses HTTP; use it only over a trusted, protected connection.
