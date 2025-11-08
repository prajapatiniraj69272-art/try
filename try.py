import serial
import matplotlib.pyplot as plt
import time

# -------- SETTINGS --------
COM_PORT = "COM3"      # Your Arduino COM Port
BAUD_RATE = 115200      # Must match Arduino
PLOT_WINDOW = 200       # Number of latest points to keep on screen
# --------------------------

ser = serial.Serial(COM_PORT, BAUD_RATE)
time.sleep(2)  # wait for Arduino to reset

distances = []
heights = []

plt.ion()
fig, ax = plt.subplots()
line, = ax.plot(distances, heights)

ax.set_xlabel("Distance (cm)")
ax.set_ylabel("Height (cm)")
ax.set_title("Live Road Profile Mapping")

while True:
    try:
        data = ser.readline().decode().strip()

        if "," in data:
            d, h = data.split(",")
            distance = float(d)
            height = float(h)

            distances.append(distance)
            heights.append(height)

            # Keep only latest N points for scrolling effect
            if len(distances) > PLOT_WINDOW:
                distances = distances[-PLOT_WINDOW:]
                heights = heights[-PLOT_WINDOW:]

            line.set_xdata(distances)
            line.set_ydata(heights)

            ax.relim()
            ax.autoscale_view()

            plt.pause(0.01)

    except KeyboardInterrupt:
        print("\nStopped by user")
        ser.close()
        break
    except:
        pass


