
from gpio import *
from time import delay
from ioeclient import *

# ==========================================
# GPIO PIN MAPPING
# ==========================================

TEMP = 0
HUM = 1
ALARM = 2
LCD = 3
DOOR = 4
SMOKE = 5
RESET = 6

R = 7
G = 8
B = 9

# ==========================================
# EXPERIMENTAL THRESHOLDS
# ==========================================

TEMP_WARNING = 40
TEMP_ALARM = 50
TEMP_SAFE = 35

SMOKE_WARNING = 10
SMOKE_ALARM = 50
SMOKE_SAFE = 5

# ==========================================
# TASK INTERVALS (ms)
# ==========================================

SAMPLE_INTERVAL = 50
LCD_INTERVAL = 1000
TELEMETRY_INTERVAL = 5000

# ==========================================
# SYSTEM STATES
# ==========================================

NORMAL = 0
WARNING = 1
FIRE_ALARM = 2
RECOVERY = 3

STATE_NAMES = {
    NORMAL: "NORMAL",
    WARNING: "WARNING",
    FIRE_ALARM: "FIRE ALARM",
    RECOVERY: "RECOVERY"
}

# ==========================================
# HARDWARE INITIALIZATION
# ==========================================

def setup():

    pinMode(TEMP, IN)
    pinMode(HUM, IN)
    pinMode(SMOKE, IN)
    pinMode(RESET, IN)

    pinMode(ALARM, OUT)
    pinMode(LCD, OUT)
    pinMode(DOOR, OUT)

    pinMode(R, OUT)
    pinMode(G, OUT)
    pinMode(B, OUT)


def alarm(state):

    digitalWrite(ALARM, state)
    customWrite(DOOR, state)


def rgb(red, green, blue):

    analogWrite(R, red)
    analogWrite(G, green)
    analogWrite(B, blue)

# ==========================================
# IoT COMMUNICATION
# ==========================================

def iot_setup():

    IoEClient.setup({
        "type": "Industrial Fire Controller",
        "states": [
            {
                "name": "Temperature",
                "type": "number",
                "unit": "C",
                "decimalDigits": 1,
                "controllable": False
            },
            {
                "name": "Humidity",
                "type": "number",
                "unit": "%",
                "decimalDigits": 1,
                "controllable": False
            },
            {
                "name": "Smoke Index",
                "type": "number",
                "decimalDigits": 1,
                "controllable": False
            },
            {
                "name": "System State",
                "type": "string",
                "controllable": False
            },
            {
                "name": "Alarm",
                "type": "bool",
                "controllable": False
            },
            {
                "name": "Emergency Door Command",
                "type": "bool",
                "controllable": False
            }
        ]
    })


def telemetry(temp, hum, smoke, state, latched):

    try:

        IoEClient.reportStates([
            temp,
            hum,
            smoke,
            STATE_NAMES[state],
            int(latched),
            int(latched)
        ])

        return True

    except Exception as error:

        print("Telemetry error:", error)
        return False

# ==========================================
# OUTPUT CONTROL
# ==========================================

def update_outputs(state):

    if state == NORMAL:

        alarm(LOW)
        rgb(0, 1023, 0)

    elif state == WARNING:

        alarm(LOW)
        rgb(1023, 1023, 0)

    elif state == FIRE_ALARM:

        alarm(HIGH)
        rgb(1023, 0, 0)

    elif state == RECOVERY:

        alarm(HIGH)
        rgb(0, 0, 1023)


def update_lcd(state, temp, hum):

    if state == NORMAL:

        data = (
            f'Temp: {temp:5.1f} C\n'
            f'Hum: {hum:5.1f}%'
        )

        customWrite(LCD, data)

    elif state == WARNING:

        customWrite(LCD, 'WARNING!\nCHECK SENSORS')

    elif state == FIRE_ALARM:

        customWrite(LCD, 'FIRE ALARM!\nEVACUATE NOW')

    elif state == RECOVERY:

        customWrite(LCD, 'RECOVERY\nPRESS RESET')

# ==========================================
# MAIN CONTROL LOOP
# ==========================================

def loop():

    alarm_latched = False
    previous_reset = digitalRead(RESET) != 0

    previous_state = -1

    lcd_timer = LCD_INTERVAL
    telemetry_timer = TELEMETRY_INTERVAL

    while True:

        # Sensor acquisition

        temp = analogRead(TEMP) * 200 / 1023 - 100
        hum = analogRead(HUM) * 100 / 1023
        smoke = analogRead(SMOKE) * 100 / 1023

        reset = digitalRead(RESET) != 0

        reset_pressed = reset and not previous_reset
        previous_reset = reset

        # Environmental conditions

        danger = (
            temp >= TEMP_ALARM or
            smoke >= SMOKE_ALARM
        )

        warning = (
            temp >= TEMP_WARNING or
            smoke >= SMOKE_WARNING
        )

        safe = (
            temp < TEMP_SAFE and
            smoke < SMOKE_SAFE
        )

        # State machine

        if danger:

            alarm_latched = True
            state = FIRE_ALARM

        elif alarm_latched:

            if safe:

                state = RECOVERY

                if reset_pressed:

                    alarm_latched = False
                    state = NORMAL

            else:

                state = FIRE_ALARM

        elif warning:

            state = WARNING

        else:

            state = NORMAL

        # State transition detection

        state_changed = state != previous_state

        # Local outputs have priority

        update_outputs(state)

        # LCD scheduling

        if state_changed or lcd_timer >= LCD_INTERVAL:

            update_lcd(state, temp, hum)
            lcd_timer = 0

        # Periodic and event-driven telemetry

        if state_changed or telemetry_timer >= TELEMETRY_INTERVAL:

            telemetry(
                temp,
                hum,
                smoke,
                state,
                alarm_latched
            )

            telemetry_timer = 0

            print("State:", STATE_NAMES[state])
            print("Temperature:", temp)
            print("Humidity:", hum)
            print("Smoke:", smoke)
            print("Alarm latched:", alarm_latched)
            print("--------------------")

        previous_state = state

        delay(SAMPLE_INTERVAL)

        lcd_timer += SAMPLE_INTERVAL
        telemetry_timer += SAMPLE_INTERVAL


# ==========================================
# PROGRAM ENTRY POINT
# ==========================================

if __name__ == '__main__':

    setup()

    try:
        iot_setup()
    except Exception as error:
        print("IoT initialization error:", error)

    loop()