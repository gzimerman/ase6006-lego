# SPIKE Prime team robot

`moveforward-and-stop.py` is the editable Pybricks program. It came from
a Pybricks Code blocks export. The Python starts below the export's first
line, which stores the block layout. The robot program expects an Xbox
controller and drive motors on ports A and E.

## Set up VS Code

Install Python 3.10 or newer and open this repository folder in VS Code.
Run these commands in the integrated terminal.

**macOS or Linux**

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

**Windows**

```powershell
py -3 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
```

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

These tasks select a nearby Pybricks hub. If multiple hubs are in range,
use the CLI with the intended hub name:

```sh
.venv/bin/pybricksdev run ble --name "YOUR HUB NAME" tests/hub-smoke.py
```

On Windows use `.venv\Scripts\pybricksdev.exe` in that command.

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
