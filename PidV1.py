## Description

#This project is an abstract simulation of vehicle movement based on a bicycle model.
#The main goal is to control the steering of the vehicle so that it moves from its current position
# to a target point using a PID controller.
#The simulation also includes acceleration, braking, maximum velocity, steering angle limits, and steering rate limits.

## How It Works
#At each step, the model calculates the required steering angle based
# on the current position and heading relative to the target point.
#The calculated control output is then subject to the specified constraints:
#the maximum steering angle and the maximum steering rate. As a result,
# the model turns the steering by the angle allowed at that moment and updates its position and heading.

## PID Controller

#The PID controller calculates the steering control based on three components:
#Proportional (P) — responds to the current error. The larger the error, the stronger the control output.
#Integral (I) — accumulates the error over time.
#It can be understood as the accumulated area under the error graph
# and represents how long and how strongly the error has persisted.
#Derivative (D) — responds to the rate of change of the error.
#It shows how quickly the error is increasing or decreasing and helps reduce overshoot and prevent the system
# from moving too far in the opposite direction.

## Vehicle Model

#The model keeps track of the vehicle's position, heading, velocity, and steering angle.
#At each step, the PID controller calculates the desired steering angle based on the current state and the target position.
#The desired steering angle is then limited by the maximum steering angle
# and steering rate to determine the actual steering angle.
#Finally, the vehicle's position and heading are updated based on its velocity and steering angle.

## Parameters

# PID controller parameters:
#`Kp` — proportional coefficient.
#`Ki` — integral coefficient.
#`Kd` — derivative coefficient.
#`max_steering_angle` — maximum steering angle.
#`max_velocity` — maximum vehicle velocity.

# Initial state and target:
#`target_x`, `target_y` — target position.
#`current_x`, `current_y` — initial vehicle position.
#`heading` — initial vehicle heading.
#`velocity` — initial vehicle velocity.

## Example

#The following example uses the default values:
#Kp = 0.8
#Ki = 0
#Kd = 0.05
#max_steering_angle = 30
#max_velocity = 15
#target_x = 20
#target_y = 20
#current_x = 0
#current_y = 0
#heading = 0
#velocity = 2

#Example output:
#The object reached the target in 42 steps.
#{'x': 0.2099872821113082, 'y': 0.0023111364100524986, 'step': 1, 'heading': 0.6305763589799966, 'steering_angle': 3.0,
# 'error': 45.0, 'velocity': 2.2}
#{'x': 0.43984497223691377, 'y': 0.010400777324276841, 'step': 2, 'heading': 2.0156430496048627, 'steering_angle': 6.0,
# 'error': 44.668482348193244, 'velocity': 2.4000000000000004}
#...
#{'x': 19.982162289020003, 'y': 19.980412358265937, 'step': 48, 'heading': 47.67711024020043, 'steering_angle':
# -2.7553802963309896e-06, 'error': -2.9806832246985e-06, 'velocity': 3.6000000000000028}
#{'x': 20.0, 'y': 20.0, 'step': 49, 'heading': 47.67711024020043, 'steering_angle': -2.7553802963309896e-06,
# 'error': -2.9806832246985e-06, 'velocity': 3.0000000000000027}

## Testing

#Examples of tested target positions:
#(20, 20) — diagonal movement.
#(0, 20) — 90-degree turn.
#(-20, 0) — 180-degree turn.
#(20, 0) — straight movement.
#The tests also included different initial velocities and PID parameters to check acceleration, braking, steering,
# and target reaching behavior.

## Possible Improvements

#Add steering acceleration to make the steering dynamics more realistic.
#Extend the model to represent a more detailed vehicle model.
#Improve the target-reaching logic so that the vehicle approaches the target with a lower velocity
# instead of stopping the movement at the final step.

import math

def get_float(prompt, default=None):
    while True:
        if default is not None:
            value = input(f"{prompt} (default: {default}): ")
        else:
            value = input(prompt)
        if value == "":
            if default is not None:
                value = default
            else:
                raise ValueError("A value is required")
        try:
            value = float(value)
            return value
        except ValueError:
            print("Please enter a number")

def control_steering(target_x, target_y,
                     current_x, current_y,
                     heading, velocity,
                     dt, wheel_base,
                     acceleration, deceleration,
                     steering_rate,
                     steps, Kp=0.9, Ki=0.01, Kd=0.2,
                     max_steering_angle=30,
                     max_velocity=15):
    if dt <= 0:
        raise ValueError("dt must be positive")

    def add_result(current_x, current_y,
                   step, heading, steering_angle,
                   error, velocity):
        return {"x": current_x, "y": current_y,
                "step": step + 1,
                "heading": math.degrees(heading),
                "steering_angle": math.degrees(steering_angle),
                "error": math.degrees(error),
                "velocity": velocity}

    result = []
    steering_rate = math.radians(steering_rate)
    max_steering_angle = math.radians(max_steering_angle)
    accumulated_error = 0
    previous_error = 0
    steering_angle = 0
    error = 0

    # Calculate distance and update velocity
    for step in range(steps):
        old_velocity = velocity
        dx = target_x - current_x
        dy = target_y - current_y
        distance = math.sqrt(dx * dx + dy * dy)
        braking_distance = velocity ** 2 / (2 * deceleration)
        if distance > braking_distance:
            if velocity + acceleration * dt >= max_velocity:
                velocity = max_velocity
            else:
                velocity += acceleration * dt
        else:
            if velocity - deceleration * dt > 0:
                velocity -= deceleration * dt
            else:
                velocity = 0
        actual_acceleration = (velocity - old_velocity) / dt
        step_distance = old_velocity * dt + 0.5 * actual_acceleration * dt ** 2

        # Check if target is reached
        if distance <= step_distance:
            current_x = target_x
            current_y = target_y
            entry = add_result(current_x, current_y,
                               step, heading, steering_angle,
                               error, velocity)
            result.append(entry)
            print(f"The object reached the target in {step + 1} steps.")
            break

        # Calculate steering error and PID control
        target_heading = math.atan2(dy, dx)
        error = target_heading - heading
        error = math.atan2(math.sin(error), math.cos(error))

        p = Kp * error
        i = Ki * accumulated_error
        d = Kd * (error - previous_error) / dt

        previous_error = error
        pid = p + i + d

        # Apply steering constraints
        if pid > max_steering_angle:
            desired_steering_angle = max_steering_angle
        elif pid < -max_steering_angle:
            desired_steering_angle = -max_steering_angle
        else:
            desired_steering_angle = pid

        if steering_angle < desired_steering_angle:
            if steering_angle + steering_rate * dt > desired_steering_angle:
                steering_angle = desired_steering_angle
            else:
                steering_angle += steering_rate * dt
        elif steering_angle > desired_steering_angle:
            if steering_angle - steering_rate * dt < desired_steering_angle:
                steering_angle = desired_steering_angle
            else:
                steering_angle -= steering_rate * dt

        if ((abs(pid) > max_steering_angle or desired_steering_angle != steering_angle) and
            ((error > 0 and pid > 0) or (error < 0 and pid < 0))) :
                pass
        else:
            accumulated_error += error * dt

        # Update vehicle state
        average_velocity = (velocity + old_velocity) / 2
        angular_velocity = average_velocity / wheel_base * math.tan(steering_angle)
        heading += angular_velocity * dt
        velocity_x = average_velocity * math.cos(heading)
        velocity_y = average_velocity * math.sin(heading)
        current_x += velocity_x * dt
        current_y += velocity_y * dt

        entry = add_result(current_x, current_y,
                           step, heading, steering_angle,
                           error, velocity)
        result.append(entry)
    return result

def run_simulation(target_x, target_y,
                     current_x, current_y,
                     heading, velocity,
                     dt, wheel_base,
                     acceleration, deceleration,
                     steering_rate,
                     steps, Kp=0.9, Ki=0.01, Kd=0.2,
                     max_steering_angle=30,
                     max_velocity=15):

   result2=control_steering(target_x, target_y,
                     current_x, current_y,
                     heading, velocity,
                     dt, wheel_base,
                     acceleration, deceleration,
                     steering_rate,
                     steps, Kp, Ki, Kd,
                     max_steering_angle,
                     max_velocity)

   return result2

def get_simulation_parameters():
    # PID controller parameters
    Kp = get_float("Enter Kp:", 0.9)
    Ki = get_float("Enter Ki:", 0.01)
    Kd = get_float("Enter Kd:", 0.2)
    max_steering_angle = get_float("Enter max steering angle:", 30)
    max_velocity = get_float("Enter max velocity:", 15)

    # Initial state and target
    target_x = get_float("Enter target x:", 15)
    target_y = get_float("Enter target y:", 15)
    current_x = get_float("Enter current x:", 0)
    current_y = get_float("Enter current y:", 0)
    heading = get_float("Enter heading:", 0)
    velocity = get_float("Enter velocity:", 2)

    return {
    "Kp": Kp,
    "Ki": Ki,
    "Kd": Kd,
    "max_steering_angle": max_steering_angle,
    "max_velocity": max_velocity,
    "target_x": target_x,
    "target_y": target_y,
    "current_x": current_x,
    "current_y": current_y,
    "heading": heading,
    "velocity": velocity,
    "dt": 0.1,
    "wheel_base": 1.4,
    "acceleration": 2,
    "deceleration": 6,
    "steering_rate": 120,
    "steps": 10000
    }

if __name__ == "__main__":
    params = get_simulation_parameters()
    result1 = run_simulation(**params)

    for x in result1:
        print(x)