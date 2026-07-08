# Simulation Setup Instructions

**DO NOT ADD OR MODIFY ANYTHING**

**For each terminal ensure you are working in Ubuntu**

`wsl -d Ubuntu` → `cd ~`

## Terminal 1: ArduPilot Simulator

Launch the simulator:

1. `cd ~/ardupilot/ArduCopter` (moves to ArduCopter directory)
2. `../Tools/autotest/sim_vehicle.py --vehicle=ArduCopter --frame=hexa --no-extra-ports --out=127.0.0.1:5762`
3. `param set BATT_MONITOR 0` (turn off battery failsafe)
4. `module load map` (load an interactive GUI to see drone move) RUN THIS AFTER ALL TERMINALS ARE ON

## Terminal 2: Flight Control Script (Virtual Environment)

```
cd ~/rise-hexacopter
source simulation-venv/bin/activate
python3 main.py --interactive --serial tcp:127.0.0.1:5762
```

## Terminal 3: Camera Radar

```
cd ~/rise-hexacopter
source simulation-venv/bin/activate
python3 mock_camera.py
```
