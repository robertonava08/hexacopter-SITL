# Venator Hexacopter — Autonomous Tracking & Testing Platform

This platform enables a 6-rotor aircraft (Hexacopter) to receive real-time spatial target tracking data from a vision processing node and automatically translate those inputs into physical velocity and yaw adjustments in a high-fidelity simulation environment.

---

## System Architecture & Data Communication

The system runs entirely across localized inter-process communication (IPC) networks, separating target estimation, flight logic execution, and flight dynamics simulation. A mock camera process publishes target offsets over UDP to the flight script, which computes velocity and yaw corrections and issues them to ArduPilot SITL over a MAVLink TCP link.

---

## Environment Setup (From Scratch)

Follow this section once, the first time you set up the project. If everything below is already installed, skip ahead to **Environment Quickstart**.

### 1. Install ArduPilot SITL

Clone the ArduPilot repo and run its prereqs installer, which pulls in the SITL simulator, MAVProxy, and pymavlink:

```bash
cd ~
git clone --recurse-submodules https://github.com/ArduPilot/ardupilot.git
cd ardupilot
Tools/environment_install/install-prereqs-ubuntu.sh -y
. ~/.profile
```

This compiles a fair amount of tooling, so expect 10–15 minutes. Open a fresh terminal afterward so the updated profile paths are picked up.

### 2. Create the Project's Python Virtual Environment

```bash
cd ~/rise-hexacopter
python3 -m venv simulation-venv
source simulation-venv/bin/activate
```

### 3. Install the Flight Script's Python Dependencies

```bash
pip install pymavlink pyserial
```

`hex_mavlink` isn't on PyPI — if it's a helper module you wrote yourself, just keep it in `~/rise-hexacopter` next to `main.py` and Python will import it automatically. If it's packaged separately with its own `setup.py`, install it in editable mode instead:

```bash
pip install -e /path/to/hex_mavlink
```

---

## Environment Quickstart (Pre-Installed)

Once the setup above is done, you only need to reactivate the virtual environment for future sessions:

```bash
cd ~/rise-hexacopter
source simulation-venv/bin/activate
```

---

## Execution Sequence (Running the Platform)

To test the autonomous tracking loops smoothly, open three independent terminal windows on your desktop and run these configurations in exact order.

### Terminal 1: ArduPilot Simulator Engine

This boots up the flight dynamics physics model and coordinates a clean sensor initialization.

```bash
cd ~/ardupilot/ArduCopter
../Tools/autotest/sim_vehicle.py --vehicle=ArduCopter --frame=hexa --wipe
```

**Required Wait:** Wait roughly 45 seconds until the initialization routine stabilizes and prints `AP: EKF3 IMU0 is using GPS`.

**Disable Battery Fail-safes:** Once the `STABILIZE>` prompt appears, type the following parameter change to give the simulator infinite runtime:

```
param set BATT_MONITOR 0
```

**Launch UI (Optional):** To bring up the visible structural tracking window, type:

```
module load map
```

### Terminal 2: Core Flight Script

This script launches the state machine handling connections, telemetry, and manual options.

```bash
cd ~/rise-hexacopter
source simulation-venv/bin/activate
python3 main.py --interactive --serial tcp:127.0.0.1:5762
```

Choose option **6** (Autonomous Person-Following Mission).

The system will automatically switch its mode to `GUIDED`, arm the motors, and run a 6-second climbing sequence up to its safe tracking staging altitude (5.0 m).

### Terminal 3: Visualizer Radar & Camera Emulation

This script spins up a real-time tracking display to pipe location coordinate vectors straight into your background control loop thread.

```bash
cd ~/rise-hexacopter
source simulation-venv/bin/activate
python3 mock_camera.py
```

---

## Core Tracking Parameters

The following control parameters can be tweaked inside the header definitions of `main.py` to refine tracking aggressiveness:

| Parameter | Value | Description |
|---|---|---|
| `TARGET_DISTANCE_M` | `3.0` | Desired holding range from target focal center. |
| `forward_vel` | `0.5 m/s` | Translation step velocity to close distance gaps. |
| `yaw_rate` | `5.0 deg/s` | Angular rotation speed to keep targets bound to screen center vectors. |
