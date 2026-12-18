# Running the app on Uberspace

These steps set up the attendance-list app on an Uberspace account. It runs as a
background service on port **8844**, and Uberspace serves it at your domain
over HTTPS.

All commands are run in an SSH session on your Uberspace account.

## 0. Check which Uberspace platform you are on

Uberspace has two platforms, and steps 3 and 4 differ between them:

```shell
command -v supervisorctl >/dev/null && echo "Uberspace 7" || echo "Uberspace 8"
```

## 1. Get the code

```shell
cd ~
git clone https://github.com/tpplural/dbos-app-starter.git
cd ~/dbos-app-starter
```

If the GitHub repository is private, git will ask for credentials (a personal
access token or SSH key).

## 2. Create the virtual environment and install dependencies

Uberspace 7 defaults to Python 2.7, so use an explicit Python 3 version there.
On Uberspace 8, plain `python3` is already Python 3.14.

```shell
cd ~/dbos-app-starter
python3.12 -m venv .venv          # Uberspace 8: python3 -m venv .venv
.venv/bin/pip install --upgrade pip
.venv/bin/pip install -r requirements.txt
```

Quick test (stop it with Ctrl+C):

```shell
.venv/bin/fastapi run app/main.py --host 0.0.0.0 --port 8844
```

In a second SSH session, `curl -s http://localhost:8844/ | head` should print
the form HTML.

Two requirements:
- **`--host 0.0.0.0` is required.** Uberspace cannot route traffic to an app
  that listens only on `127.0.0.1` / `localhost`.
- **Run from the repo folder.** The app loads images, the font and the form by
  relative path, so its working directory must be `~/dbos-app-starter`.

## 3. Run it as a service (starts automatically, restarts on crash)

### Uberspace 8 (systemd)

```shell
uberspace service add listy \
  "$HOME/dbos-app-starter/.venv/bin/fastapi run app/main.py --host 0.0.0.0 --port 8844" \
  --workdir "$HOME/dbos-app-starter" \
  --directive Restart=always
```

This creates, starts and enables the service. Useful commands:

```shell
uberspace service list
systemctl --user status listy.service
systemctl --user restart listy.service
journalctl --user -u listy.service -n 50 --no-pager   # logs
```

### Uberspace 7 (supervisord)

Create `~/etc/services.d/listy.ini`:

```ini
[program:listy]
directory=%(ENV_HOME)s/dbos-app-starter
command=%(ENV_HOME)s/dbos-app-starter/.venv/bin/fastapi run app/main.py --host 0.0.0.0 --port 8844
autostart=yes
autorestart=yes
```

Load and start it:

```shell
supervisorctl reread
supervisorctl update
supervisorctl status listy
```

Useful commands: `supervisorctl restart listy`, `supervisorctl tail listy stderr`
(logs; files are also in `~/logs/`).

## 4. Connect your domain to the app

### Uberspace 8

```shell
uberspace web backend add / port 8844 --force
uberspace web backend list
```

### Uberspace 7

```shell
uberspace web backend set / --http --port 8844
uberspace web backend list
```

Uberspace handles HTTPS, so open `https://<your-account-domain>/` in a browser.

Mount the app at `/` (the domain root), not at a subpath. The form uses absolute
links (`/submit`, `/kolektyw2.png`), and those break under a subpath.

## Updating to a new version

```shell
cd ~/dbos-app-starter
git pull
.venv/bin/pip install -r requirements.txt
systemctl --user restart listy.service    # Uberspace 7: supervisorctl restart listy
```

## Troubleshooting

- **"502 Bad Gateway" / site not reachable**: the service isn't running or isn't
  on port 8844. Check the service status and logs (step 3) and
  `uberspace web backend list`.
- **Form loads but PDF download fails with an error**: usually a wrong working
  directory, so the images or font can't be found. Check that the service's
  workdir/`directory=` is `~/dbos-app-starter`.

References: [Uberspace 8 manual](https://u8manual.uberspace.de/),
[Uberspace 7 manual](https://u7manual.uberspace.de/).
