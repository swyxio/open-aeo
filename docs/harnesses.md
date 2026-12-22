# Running the seven harnesses

Latent Space's tracker asks each model through its maker's own coding agent, with that agent's
system prompt and web search on. `catalog.py` does the same:

| Model | Command it runs | Log in on a server |
|---|---|---|
| GPT-6.2 Sol, GPT-6.3 Astra | `codex exec` | `codex login --device-auth` |
| Claude Fable 5.2, Claude Opus 5.6 | `claude -p` | `claude auth login` |
| Grok 4.7 | `cursor-agent -p` | `NO_OPEN_BROWSER=1 cursor-agent login` |
| Muse Spark 1.3 | `muse exec` | `muse`, then follow its sign-in |
| SWE-2.1 | `devin -p` | `devin auth login --force-manual-token-flow` |

Each uses the subscription or credits of the account you log in with. Which model goes with which
command is set in `models.toml`. The Grok and SWE model names there still need confirming against
the logged-in CLIs: `cursor-agent --list-models` and `devin models list`.

## On a server

A clean machine also keeps your own files, memories and skills out of the answers. Use Ubuntu
24.04 with about 8 GB of memory, from any provider.

1. Read `scripts/cloud-setup.sh`, copy it to the server and run it as root. It installs the CLIs from
   their official installers and creates a user, `aeo`, with no admin rights.
2. Run `tailscale up --ssh` and open the link it prints. Once you can reach the server over
   Tailscale, close port 22 in your provider's firewall.
3. `su - aeo`, then log in to each CLI with the commands above.
4. `cd ~/open-aeo && python3 catalog.py doctor` asks each model one tiny question. Fix any FAIL first.
5. Try one question: `scripts/cloud-run.sh --category ai-sandbox`. Read the answers.
6. Start everything: `tmux new -s aeo scripts/cloud-run.sh`. Press Ctrl-b then d to leave it running;
   `tmux attach -t aeo` brings it back. When a subscription hits its limit it waits and retries.

Copy the answers home from your own computer, then extract and build there:

```bash
rsync -a aeo@<server>:open-aeo/data/catalog/ data/catalog/
```

Delete the server when you are done. It holds your logins, so log out of each CLI first.
