#import RPi.GPIO as GPIO # pyright: ignore[RPi.GPIO]
import time
import sqlite3
import tkinter as tk
from tkinter import ttk
from PIL import Image

H_Upper_scale = 100
H_Lower_scale = 0

def create_main_window():
    # Create the main application window
    root = tk.Tk()
    root.title("Environmental Monitoring System")
    root.geometry("400x300")

    # Set global style for the application
    style = ttk.Style()
    style.theme_use('clam')
    style.configure('TFrame', background='#f0f0f0')
    style.configure('TLabel', background='#f0f0f0', font=('Arial', 10))
    style.configure('TButton', font=('Arial', 10))
    style.configure('TScale', background='#f0f0f0')

    # Create main frame to hold all widgets
    main_frame = ttk.Frame(root, padding="20 10")
    main_frame.pack(fill=tk.BOTH, expand=True)

    # Create the main menu within the main frame
    create_main_menu(main_frame)
    return root

def create_main_menu(frame):
    # Add a label to the main menu
    ttk.Label(frame, text="Select a parameter to adjust", font=('Arial', 14)).pack(pady=20)
    
    # Add buttons for Temperature and Humidity
    ttk.Button(frame, text="Temperature", command=lambda: open_threshold_window("Temperature")).pack(fill=tk.X, pady=10)
    ttk.Button(frame, text="Air_Humidity", command=lambda: open_threshold_window("Air_Humidity")).pack(fill=tk.X, pady=10)
    ttk.Button(frame, text="References", command=lambda: References()).pack(fill=tk.X, pady=10)
    
def References():
    # Create a new window for references
    References_window = tk.Toplevel()
    References_window.title("References")
    References_window.geometry("800x400")
    
    # Create a frame within the new window
    frame = ttk.Frame(References_window, padding="20 10")
    frame.pack(fill=tk.BOTH, expand=True)
    Creat_References(frame)
    
def Creat_References(frame):
    # Add a label to the main menu
    ttk.Label(frame, text="Agri_Plants", font=('Arial', 14)).pack(pady=20)
    
    # Add buttons for Temperature and Humidity
    ttk.Button(frame, text="Corn", command=lambda: Show_window("Corn")).pack(fill=tk.X, pady=10)
    ttk.Button(frame, text="Wheat", command=lambda: Show_window("Wheat")).pack(fill=tk.X, pady=10)
    ttk.Button(frame, text="Cotton", command=lambda: Show_window("Cotton")).pack(fill=tk.X, pady=10)
    ttk.Button(frame, text="Rice", command=lambda: Show_window("Rice")).pack(fill=tk.X, pady=10)
    ttk.Button(frame, text="Sweet potato", command=lambda: Show_window("Sweet potato")).pack(fill=tk.X, pady=10)

    
def Show_window(parameter):
    if parameter == "Corn":
        image = Image.open("picture/Corn.jpeg")
        image.show()
    elif parameter == "Wheat":
        image = Image.open("Wheat.jpeg")
        image.show()
    elif parameter == "Cotton":
        image = Image.open("picture/Cotton.jpeg")
        image.show()
    elif parameter == "Sweet potato":
        image = Image.open("picture/Sweet_potato.jpeg")
        image.show()
    else:
        image = Image.open("picture/Rice.jpeg")
        image.show()
        
def open_threshold_window(parameter):
    # Create a new window for threshold adjustment
    threshold_window = tk.Toplevel()
    threshold_window.title(f"{parameter} Threshold Adjustment")
    threshold_window.geometry("400x200")

    # Create a frame within the new window
    frame = ttk.Frame(threshold_window, padding="20 10")
    frame.pack(fill=tk.BOTH, expand=True)

    # Add a label for the parameter being adjusted
    ttk.Label(frame, text=f"{parameter} Threshold Adjustment", font=('Arial', 12)).grid(row=0, column=0, columnspan=3, pady=10)

    # Add labels for lower and upper limits
    ttk.Label(frame, text="Lower limit:").grid(row=1, column=0, sticky="e", padx=5, pady=5)
    ttk.Label(frame, text="Upper limit:").grid(row=2, column=0, sticky="e", padx=5, pady=5)

    # Create scale widgets for adjusting thresholds
    lower_scale = ttk.Scale(frame, from_=0, to=100, orient="horizontal")
    upper_scale = ttk.Scale(frame, from_=0, to=100, orient="horizontal")

    lower_scale.grid(row=1, column=1, sticky="ew", padx=5, pady=5)
    upper_scale.grid(row=2, column=1, sticky="ew", padx=5, pady=5)

    # Create labels to display current values
    lower_label = ttk.Label(frame, text="0.0")
    upper_label = ttk.Label(frame, text="0.0")

    lower_label.grid(row=1, column=2, padx=5, pady=5)
    upper_label.grid(row=2, column=2, padx=5, pady=5)

    # Bind the scale movement to value update
    lower_scale.configure(command=lambda v: L_update_value(lower_label, v))
    upper_scale.configure(command=lambda v: U_update_value(upper_label, v))
    
    # Configure column weight for responsive layout
    frame.columnconfigure(1, weight=1)
    
    global Upper_scale, Lower_scale
    Upper_scale = upper_scale.get()

def U_update_value(label, value):
    # Update the label with the current scale value
    global H_Upper_scale
    value = float(value)
    label.configure(text=f"{float(value):.1f}")
    H_Upper_scale = value

def L_update_value(label, value):
    # Update the label with the current scale value
    global H_Lower_scale
    value = float(value)
    label.configure(text=f"{float(value):.1f}")
    H_Lower_scale = value

root = create_main_window()
root.mainloop()

def DHT11():
    for retry in range(MAX_RETRIES):
        try:
            GPIO.setup(data, GPIO.OUT)
            GPIO.output(data, GPIO.HIGH)
            time.sleep(0.05)
            GPIO.output(data, GPIO.LOW)
            time.sleep(0.022)
            GPIO.output(data, GPIO.HIGH)
            GPIO.setup(data, GPIO.IN)

            timeout = time.perf_counter() + 0.1
            while GPIO.input(data) == GPIO.LOW:
                if time.perf_counter() > timeout:
                    break
            timeout = time.perf_counter() + 0.1
            while GPIO.input(data) == GPIO.HIGH:
                if time.perf_counter() > timeout:
                    break
            
            tmp = []
            for i in range(40):
                timeout = time.perf_counter() + 0.1
                while GPIO.input(data) == GPIO.LOW:
                    if time.perf_counter() > timeout:
                        break
                start = time.perf_counter()
                timeout = time.perf_counter() + 0.1
                while GPIO.input(data) == GPIO.HIGH:
                    if time.perf_counter() > timeout:
                        break
                elapsed = time.perf_counter() - start
                if elapsed > 0.000035:
                    bit = 1
                else:
                    bit = 0
                tmp.append(bit)
            
            humidity_integer = int(''.join(map(str, tmp[0:8])), 2)
            humidity_decimal = int(''.join(map(str, tmp[8:16])), 2)
            temperature_integer = int(''.join(map(str, tmp[16:24])), 2)
            temperature_decimal = int(''.join(map(str, tmp[24:32])), 2)
            checksum = int(''.join(map(str, tmp[32:40])), 2)
            
            sum_calculated = humidity_integer + humidity_decimal + temperature_integer + temperature_decimal
            if checksum == sum_calculated % 256:
                return humidity_integer + humidity_decimal / 10, temperature_integer + temperature_decimal / 10
        except Exception:
            pass
    return None, None

def moving_average_filter(value, queue):
    queue.append(value)
    if len(queue) > WINDOW_SIZE:
        queue.pop(0)
    return sum(queue) / len(queue)

GPIO.setwarnings(False)
GPIO.setmode(GPIO.BCM)
i = 0
servo_pin = 20
GPIO.setup(servo_pin, GPIO.OUT)
pwm = GPIO.PWM(servo_pin, 50)
pwm.start(0)

data = 18
MAX_RETRIES = 8
WINDOW_SIZE = 14
humidity_queue = []
temperature_queue = []

GPIO.setup(23,GPIO.OUT)#23->24
GPIO.setup(25,GPIO.OUT)
GPIO.setup(8,GPIO.OUT)
GPIO.setup(19,GPIO.OUT)#19->7
GPIO.setup(26,GPIO.OUT)

GPIO.setup(21,GPIO.IN)#21->16
GPIO.setup(24,GPIO.IN)#24->20

GPIO.output(23,GPIO.HIGH)
GPIO.output(25,GPIO.LOW)
GPIO.output(8,GPIO.HIGH)
GPIO.output(19,GPIO.HIGH)
GPIO.output(26,GPIO.LOW)

conn = sqlite3.connect('/home/casey/Desktop/Auto_agcSystem/dht11_data.db')
c = conn.cursor()
c.execute('''CREATE TABLE IF NOT EXISTS sensor_data
             (id INTEGER PRIMARY KEY,
             humidity REAL,
             temperature REAL,
             timestamp DATETIME DEFAULT CURRENT_TIMESTAMP)''')

flag = 1
flag0 = 0
flag1 = 1

try:
    while True:
        pwm.start(0)
        air_humidity, temperature = DHT11()
        if air_humidity is not None and temperature is not None and air_humidity<100 and temperature<100:
            filtered_humidity = moving_average_filter(air_humidity, humidity_queue)
            filtered_temperature = moving_average_filter(temperature, temperature_queue)
            i += 1
            print(f'{i}: Air_Humidity: {filtered_humidity:.1f}%, Temperature: {filtered_temperature-15:.1f}*C')
            
            c.execute("INSERT INTO sensor_data (humidity, temperature) VALUES (ROUND(?,1), ROUND(?,1))", (filtered_humidity, filtered_temperature - 15))
            conn.commit()
            
            if int(air_humidity) >= H_Upper_scale and flag == 0:
                GPIO.output(25,GPIO.LOW)
                GPIO.output(8,GPIO.LOW)
                time.sleep(0.5)
                GPIO.output(8,GPIO.HIGH)
                time.sleep(0.5)
                GPIO.output(8,GPIO.LOW)
                time.sleep(0.5)
                GPIO.output(8,GPIO.HIGH)
                flag = 1
            elif int(air_humidity) < H_Lower_scale and flag == 1:
                GPIO.output(25,GPIO.HIGH)
                GPIO.output(8,GPIO.LOW)
                time.sleep(0.5)
                GPIO.output(8,GPIO.HIGH)
                flag = 0

        if (GPIO.input(21) == False and flag1 == 1):
            GPIO.output(26,GPIO.HIGH)
            print("Soli_humidity is too Low!")
            flag1 = 0
        elif (GPIO.input(21) == True and flag1 == 0):
            GPIO.output(26,GPIO.LOW)
            print("Soli_humidity is appropriate!")
            flag1 = 1

        #lift the cover    
        if (GPIO.input(24) == False and flag0 == 0):
            pwm.ChangeDutyCycle(7.5)
            flag0 = 1
        elif (GPIO.input(24) != False and flag0 == 1):
            pwm.ChangeDutyCycle(2.5)
            flag0 = 0
        time.sleep(1)
        
except KeyboardInterrupt:
    print("Program stopped.")
finally:
    conn.commit()
    GPIO.cleanup()
    conn.close()
    
