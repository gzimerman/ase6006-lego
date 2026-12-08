# SPIKE Prime team robot

`moveforward-and-stop.py` is the editable Pybricks program. It came from
a Pybricks Code blocks export. The Python starts below the export's first
line, which stores the block layout. The robot program expects an Xbox
controller and drive motors on ports A and E.

## Set up VS Code

Install uv once using the instructions for your operating system.
[Official uv installation guide](https://docs.astral.sh/uv/getting-started/installation/)

### Add uv to your PATH on macOS with zsh

If uv is installed in `$HOME/.local/bin`, run this once. It saves the PATH
entry in `~/.zshrc` for future zsh terminals and loads it in the current one.

```zsh
path_line='export PATH="$HOME/.local/bin:$PATH"'
grep -qxF "$path_line" ~/.zshrc 2>/dev/null || printf '\n%s\n' "$path_line" >> ~/.zshrc
source ~/.zshrc
uv --version
```

If you installed uv elsewhere, use the directory that contains its
executable. After changing PATH, quit and reopen VS Code so its tasks
can find uv.

### Install the project dependencies

Open the repository folder in VS Code and run these commands in its terminal.

```sh
uv python install 3.12
uv sync --locked
```

uv creates `.venv` and installs the dependency versions from `uv.lock`.

## Run on the hub

1. Choose one laptop to run a test. Ask the teammate using Pybricks Code
   to disconnect the hub in the browser, then power on the hub. Keep the
   hub nearby and enable Bluetooth on the laptop.
2. In the VS Code Command Palette, choose **Tasks: Run Task**, then
   **Pybricks: Test hub connection**. Look for
   `SPIKE Prime Bluetooth connection OK` in the task terminal.
3. Save your edits and choose **Pybricks: Run robot program** from the same
   menu. The program runs on the SPIKE Prime, and output appears in VS Code.
   Stop the program before handing off the hub to another teammate.

The VS Code tasks target the hub named `Boss man`. If you rename the hub,
update the name in `.vscode/tasks.json`.

You can also run the print-only connection helper from the terminal:

```sh
uv run --locked python robot_connection.py
```

## Drive with WASD

Disconnect Pybricks Code and power on `Boss man`. In VS Code, choose
**Tasks: Run Task**, then **Pybricks: Drive with WASD**, or run:

```sh
uv run --locked python wasd_control.py
```

Click the **Drive Boss man** window and hold **W** to go forward, **S** to
reverse, or **A** and **D** to turn in place. Release the key or switch away
from the window to brake. **Space** also brakes, and **Q** quits and
disconnects. The hub brakes after 300 ms without a movement command and
exits after three seconds without a message from the controller.

## Work as a team

Each teammate accepts the GitHub invitation, clones the private repository,
and opens their own copy in VS Code. Start new work from the latest `main`.

```sh
git switch main
git pull --ff-only
git switch -c yourname/change-description
# Edit and test, then stage the files you changed.
git add moveforward-and-stop.py
git commit -m "Describe the change"
git push -u origin HEAD
```

Open a pull request. Put the tested commit and what happened on the robot
in the description. Have a teammate review it before merging. Pick one
person to run each hardware test so the team knows which branch is on the hub.

[Pybricks guide for VS Code](https://pybricks.com/project/pybricks-other-editors/)
