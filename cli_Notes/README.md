# cli_Notes

Small terminal commands for keeping daily notes in a Git repo and for
adding to Google Tasks and Google Calendar.

| Command | What it does |
|---|---|
| `note "text"` | Add a timestamped line to today's notes page and push it |
| `note` | Open today's page in an editor (nano by default); pushes on close |
| `note -l` | Show today's notes |
| `notes-sync` | Pull remote changes and push anything not yet uploaded |
| `task "Call the bank" friday` | Add a Google Task (due date optional) |
| `task list` / `task done 3` | List open tasks / check one off |
| `calendar "Dentist Friday at 2pm"` | Add an event using Google's natural-language Quick Add |
| `calendar` / `calendar today` | Show the next 7 days / today |
| `calendar undo` | Remove the event you just added |

Each command has plain-language help: `note help`, `task help`, `calendar help`.

## Install

```bash
git clone https://github.com/OGRAi/cli_Notes.git
cd cli_Notes
./install.sh
```

This copies the commands into `~/.local/bin` and sets up Google's Python
libraries in `~/.local/share/google-cli/venv`. Running it again just
refreshes the installed copies.

### Notes repo

`note` writes to `~/notes` (override with `NOTES_DIR`). That folder must be a
Git repo with a remote you can push to, for example:

```bash
git clone https://github.com/<you>/notes.git ~/notes
```

Pages are filed as `YYYY/MM/YYYY-MM-DD.md`. The editor is `$NOTES_EDITOR`,
then `$EDITOR`, then `nano`.

### Google Tasks and Calendar (one time)

1. In Google Cloud Console, create a project and enable the **Google Tasks API**
   and **Google Calendar API**.
2. Create an OAuth client of type **Desktop app** and download its JSON.
3. Save it as `~/.config/google-cli/credentials.json`.
4. Run `task setup` and sign in in the browser that opens.

The sign-in token is saved to `~/.config/google-cli/token.json` (readable only
by you) and refreshed automatically.

**Never commit `credentials.json` or `token.json`.** The `.gitignore` blocks them.

## Layout

```
bin/note, bin/notes-sync    Bash scripts
bin/task, bin/calendar      Python scripts (install.sh points them at the venv)
lib/google_login.py         Shared Google sign-in
requirements.txt            Google client libraries
install.sh                  Installer
```
