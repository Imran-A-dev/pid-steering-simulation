# PID Steering Simulation

An interactive vehicle steering simulation developed in Python using a PID controller and the kinematic bicycle model.

The project demonstrates PID-based steering control, vehicle motion, acceleration and braking, and trajectory tracking. It also includes a graphical interface for configuring simulation parameters, visualizing vehicle movement, and analyzing simulation results.

## Preview

![Simulation Demo](assets/demo.gif)

## Features

- **PID-based steering control** (Proportional, Integral, Derivative)
- **Conditional integration anti-windup mechanism**
- **Kinematic bicycle model**
- **Steering angle limitation**
- **Steering rate limitation**
- **Acceleration and braking**
- **Maximum velocity constraint**
- **Interactive graphical interface** built with Pygame
- **Adjustable PID and vehicle parameters**
- **Vehicle trajectory visualization**
- **Front and rear axle visualization**
- **Simulation statistics** and performance metrics

## Graphical Interface

### Main Menu
![Main Menu](assets/main_menu.png)

The main menu provides access to the simulation, PID settings, and application exit.

### PID and Simulation Settings
![PID and Simulation Settings](assets/settings.png)

The settings interface allows the user to modify controller and vehicle parameters before starting a simulation.

The available parameters include PID coefficients, initial vehicle state, target coordinates, time step (`dt`), wheelbase, acceleration, deceleration, steering rate, and simulation step limit.

### Simulation Visualization
![Simulation Visualization](assets/simulation.png)

The visualization displays the vehicle, its trajectory, target position, and movement during the simulation.

The vehicle is represented using its front and rear axle positions, with the rear axle serving as the reference point for the kinematic model.

### Simulation Statistics
![Simulation Statistics](assets/statistics.png)

After the simulation is completed, the statistics panel provides information about steering accuracy and vehicle movement.

## PID Controller

The steering controller consists of three components:

- **Proportional (P):** responds to the current angular error between the vehicle heading and the direction toward the target.
- **Integral (I):** accumulates the angular error over time to account for persistent error.
- **Derivative (D):** responds to the rate of change of the angular error.

The controller output is constrained by the maximum steering angle.

The project also implements a **conditional integration anti-windup mechanism**. Integral accumulation is restricted when the controller output or steering actuator is constrained and the current error would drive the control further in the same direction. This helps prevent excessive accumulation of the integral term during steering saturation.

## Vehicle Model

The simulation uses a kinematic bicycle model to represent vehicle motion.

The model calculates changes in vehicle position and heading based on:
- Vehicle velocity
- Steering angle
- Wheelbase
- Vehicle heading

Acceleration and braking are determined using the distance to the target and the calculated braking distance. The model also includes maximum velocity, steering angle, and steering rate constraints.

### Coordinate Reference

The **rear axle** is used as the reference point for vehicle position.

Therefore, the vehicle coordinates `(x, y)` and target coordinates (`Target X`, `Target Y`) refer to the rear axle rather than the vehicle center or front axle. The front axle position is calculated using the rear axle position, heading, and wheelbase.

## Visualization

The graphical interface is implemented with Pygame. The simulation trajectory is calculated first, after which the visualization displays the vehicle moving along the recorded trajectory.

### Distance-Based Interpolation

An important implementation detail is that interpolation between simulation states is based on **traveled distance** rather than directly on simulation time.

The visualization advances along the trajectory using the vehicle's interpolated velocity and elapsed frame time. However, the interpolation between two recorded states is parameterized by the traveled distance along the corresponding segment. Consequently, the displayed movement is not a direct time-based playback of the simulation steps.

## Simulation Statistics

The statistics panel displays the following metrics:

| Metric | Description |
| :--- | :--- |
| **Average Angular Error** | Average absolute angular error across simulation steps |
| **Maximum Angular Error** | Maximum absolute angular error |
| **Final Angular Error** | Absolute angular error at the final recorded step |
| **Total Distance** | Sum of distances between consecutive recorded positions |
| **Simulation Steps** | Number of recorded simulation steps |
| **Simulation Time** | Calculated as the number of steps multiplied by `dt` |

Angular errors are displayed in degrees, distance in meters, and simulation time in seconds.

> **Important:** Final angular error represents the difference between the vehicle heading and the target direction at the final recorded step. It does not represent the remaining distance to the target.

## Implementation Notes and Limitations

The current implementation contains several simplifications that are important when interpreting the results:

1. **Distance-Based Visualization Interpolation:** The visualization interpolates between recorded states according to traveled distance rather than simulation time. Although elapsed frame time is used to advance the animation, the interpolation parameter itself is distance-based. Therefore, the displayed animation should not be interpreted as an exact real-time playback of the simulation.
2. **Final Position Correction:** The simulation currently retains a direct position correction when the vehicle reaches the target condition. If the remaining distance to the target is less than or equal to the calculated distance for the current step, the rear axle coordinates are directly set to the target coordinates. This means that the vehicle can effectively jump to the target position instead of reaching it entirely through the kinematic motion model. This correction also affects the calculated total path length, since the statistics module sums the distances between consecutive recorded positions.
3. **Rear Axle Reference Point:** The rear axle is the reference point for the vehicle's position and target coordinates. Therefore, reaching the target means that the rear axle reaches the specified coordinates. The front axle will generally be located elsewhere, depending on the vehicle heading and wheelbase.

These implementation details should be considered when evaluating the simulation and its statistics.

## Installation

1. Make sure Python is installed.
2. Install the required dependency:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the application from the project directory:

```bash
python main.py
```

From the main menu, you can:
- Open the simulation visualization.
- Configure PID and vehicle parameters.
- Start the simulation.
- Review the resulting statistics.

## Project Structure

```text
pid-steering-simulation/
│
├── assets/
│   ├── demo.gif
│   ├── main_menu.png
│   ├── settings.png
│   ├── simulation.png
│   └── statistics.png
│
├── main.py
├── PidV1.py
├── settings.py
├── visualization.py
├── simulation_statistics.py
├── requirements.txt
├── README.md
├── .gitignore
└── LICENSE
```

### Source Files

- `main.py` — initializes Pygame, defines default parameters, and handles the main menu.
- `PidV1.py` — implements the PID controller, vehicle motion model, acceleration, braking, and steering constraints.
- `settings.py` — provides the graphical interface for editing and validating simulation parameters.
- `visualization.py` — handles trajectory calculation, interpolation, vehicle rendering, and simulation visualization.
- `simulation_statistics.py` — calculates simulation metrics and displays the statistics panel.

## Technologies

- **Python**
- **Pygame**
- **PID Control**
- **Kinematic Bicycle Model**