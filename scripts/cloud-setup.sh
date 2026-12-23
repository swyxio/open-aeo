#!/usr/bin/env bash
# Prepare a fresh Ubuntu 24.04 server to collect answers. Run once, as root:
#
#   bash cloud-setup.sh [git-branch]
#
# It creates a user `aeo` with no admin rights, and installs tmux, Tailscale, the repo and the
# five agent CLIs that answer (docs/harnesses.md). It handles no passwords or keys: you log in
# to each service yourself afterwards. Safe to run again.
set -euo pipefail

REPO=https://github.com/swyxio/open-aeo.git
BRANCH=${1:-main}
RUN_USER=aeo

[ "$(id -u)" = 0 ] || { echo "Run this as root." >&2; exit 1; }
. /etc/os-release
[ "$ID" = ubuntu ] || { echo "This script expects Ubuntu, found $ID." >&2; exit 1; }

export DEBIAN_FRONTEND=noninteractive
apt-get update -q
apt-get install -yq git tmux curl ca-certificates python3 bubblewrap cron

# The agents run as this user, so nothing they do can change the system.
id "$RUN_USER" >/dev/null 2>&1 || adduser --disabled-password --gecos "" "$RUN_USER"
if [ -f /root/.ssh/authorized_keys ]; then
  install -d -m 700 -o "$RUN_USER" -g "$RUN_USER" "/home/$RUN_USER/.ssh"
  install -m 600 -o "$RUN_USER" -g "$RUN_USER" /root/.ssh/authorized_keys "/home/$RUN_USER/.ssh/authorized_keys"
fi

# Download each installer in full before running it, so a dropped connection can't run half of one.
fetch() { curl -fsSL --proto '=https' --retry 3 -o "$2" "$1"; }

if ! command -v tailscale >/dev/null; then
  t=$(mktemp); fetch https://tailscale.com/install.sh "$t"; sh "$t"; rm -f "$t"
fi

user_setup=$(mktemp)
cat > "$user_setup" <<'EOS'
set -euo pipefail
export PATH="$HOME/.local/bin:$PATH"
cd "$HOME"
grep -q '.local/bin' .bashrc || echo 'export PATH="$HOME/.local/bin:$PATH"' >> .bashrc
if [ -d open-aeo/.git ]; then git -C open-aeo fetch -q origin && git -C open-aeo checkout -q "$2" && git -C open-aeo pull -q --ff-only
else git clone -q --branch "$2" "$1" open-aeo; fi
failed=""
while read -r cmd url; do
  command -v "$cmd" >/dev/null && { echo "have $cmd"; continue; }
  echo "installing $cmd"
  f=$(mktemp)
  # setsid: no terminal, so an installer cannot stop to ask a question. Some then fail at a login
  # step after installing fine, so only the command being there counts.
  curl -fsSL --proto '=https' --retry 3 -o "$f" "$url" &&
    { CODEX_NON_INTERACTIVE=1 setsid -w bash "$f" </dev/null >"$HOME/install-$cmd.log" 2>&1 || true; }
  hash -r; "$cmd" --version >/dev/null 2>&1 </dev/null || failed="$failed $cmd"
  rm -f "$f"
done <<LIST
claude https://claude.ai/install.sh
codex https://chatgpt.com/codex/install.sh
cursor-agent https://cursor.com/install
muse https://dev.meta.ai/install.sh
devin https://cli.devin.ai/install.sh
agy https://antigravity.google/cli/install.sh
LIST
python3 open-aeo/aeo.py check
[ -z "$failed" ] || { echo "NOT INSTALLED:$failed (see ~/install-<name>.log)" >&2; exit 1; }
EOS
chmod 644 "$user_setup"
runuser -l "$RUN_USER" -c "bash $user_setup '$REPO' '$BRANCH'"
rm -f "$user_setup"

cat <<EOF

Done. Next, in order (docs/harnesses.md has the details):
  1. tailscale up --ssh          join your private network (prints a link to open)
  2. su - $RUN_USER              then log in to each CLI
  3. cd ~/open-aeo && python3 catalog.py doctor
  4. crontab -e                  then add: 0 * * * * \$HOME/open-aeo/scripts/cloud-run.sh
EOF
