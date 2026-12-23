# Running the harnesses

Latent Space's tracker asks each model through its maker's own coding agent, with that agent's
system prompt and web search on. `catalog.py` does the same:

| Model | Command it runs | Log in on a server |
|---|---|---|
| GPT-6.2 Sol, GPT-6.3 Astra | `codex exec` | `codex login --device-auth` |
| Claude Fable 5.2, Claude Opus 5.6 | `claude -p` | `claude auth login` |
| Grok 4.7 | `cursor-agent -p` | `NO_OPEN_BROWSER=1 cursor-agent login` |
| Muse Spark 1.3 | `muse exec` | `muse login` |
| SWE-2.1 | `devin -p` | `devin auth login --force-manual-token-flow` |
| Gemini 4 Neon (not in their tracker) | `agy -p` | `agy login --no-browser` |
| DeepSeek V4.1 Flash, Qwen 3.8 Flash, GLM 5.4 (not in their tracker) | none, see below | `OPENROUTER_API_KEY` in `~/.config/keys.env` |

Each uses the plan of the account you log in with. Which model goes with which command is set in
`models.toml`.

The open models have no coding agent of their own, so they answer through OpenRouter with its web
search on, billed by usage. (OpenCode 1.19.6 froze on long answers on our server.)

### Paying by usage instead of a plan

| Harness | By usage? |
|---|---|
| Antigravity (Gemini) | Yes. Put `GEMINI_API_KEY=...` in `~/.config/keys.env` and set `AEO_GEMINI_BY_USAGE=1`; otherwise it uses the Google AI Pro login, about $200 a round cheaper. The key's project needs billing on: the free tier has no quota for Gemini 4 Neon |
| Codex (GPT) | Past the ChatGPT plan's limit, Codex spends the account's credits without saying so. A run stops at 85% of a limit; set `AEO_CODEX_CREDITS=1` to allow credits |
| Muse Code | Yes. Set `AEO_MUSE_BY_USAGE=1` and `muse login` alone works, with Meta billing by usage (about $67 a round). Otherwise it needs a Muse Code plan and stops at 90% of its limits |
| Devin | Only on top of a paid plan (Pro, $20 a month): SWE-2.1 does not run on Free. If it still refuses after you upgrade, move `~/.cache/devin/cli/*.bin` aside: that is a saved copy of the old plan's models |
| Cursor (Grok) | Only on top of a paid plan. Plus ($8 a month) fixes Grok 4.7 at medium effort; choosing high needs Premium ($30) |

Usage-billed CLI
answers record their cost as unknown, because the CLIs don't report it: watch the provider's own page.

## On a server

A clean machine also keeps your own files, memories and skills out of the answers. Use Ubuntu
24.04 with about 8 GB of memory, from any provider.

1. Read `scripts/cloud-setup.sh`, copy it to the server and run it as root. It installs the CLIs from
   their official installers and creates a user, `aeo`, with no admin rights.
2. Run `tailscale up --ssh` and open the link it prints. Once you can reach the server over
   Tailscale, close port 22 in your provider's firewall.
3. `su - aeo`, then log in to each CLI with the commands above.
4. Reading the answers uses a cheap model on OpenRouter. Put `OPENROUTER_API_KEY=...` in
   `~/.config/keys.env` and run `chmod 600` on it.
5. `cd ~/open-aeo && python3 catalog.py doctor --env-file ~/.config/keys.env` asks each model one
   tiny question. Fix any FAIL first.
6. Try one question: `python3 catalog.py run --category ai-sandbox`. Read the answers in
   `data/catalog/`. They count toward the first wave.
7. Turn on the schedule with `crontab -e`:

```
0 * * * * $HOME/open-aeo/scripts/cloud-run.sh
```

## The schedule

Cron runs `scripts/cloud-run.sh` every hour, and most hours it stops at once. It starts a new wave
14 days after the last one started, once that one is complete. For weekly, put `EVERY=7` before the
command. A wave is 8,784 answers, so expect subscription limits to interrupt it: finished answers
are kept and the next hour carries on. A wave's models are fixed when it starts, so to move to a
newer model, edit `models.toml` before the next one.

Nothing is published from a half-finished wave. If one login expires, the wave waits, so look at
`tail logs/run.log` now and then; nobody is notified.

When a wave is complete its answers are committed on the server. To publish them too, give the
`aeo` user a GitHub deploy key with write access to this one repo, switch `origin` to its SSH
address, and put `PUSH=1` before the command. It pulls before it pushes, so anyone who can push to
this repo can change what runs on the server that holds your logins.

If you retire the server, log out of each CLI before you delete it.

## Reasoning level

Every model runs at medium (`effort` in `models.toml`), and each answer records it. Latent Space's
September round used low for GPT and high for Claude, Muse and Grok, so part of any change between
September and our first round can come from the level, not only from the newer models.
