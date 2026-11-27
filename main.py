```python
import Adafruit_CharLCD
import time
import Adafruit_DHT

# LCD setup
lcd_rs = 25  # Data pin to LCD RS
lcd_en = 24  # Data pin to LCD EN
lcd_d4 = 23  # Data pin to LCD D4
lcd_d5 = 17  # Data pin to LCD D5
lcd_d6 = 18  # Data pin to LCD D6
lcd_d7 = 22  # Data pin to LCD D7
lcd_columns = 16
lcd_rows = 2

lcd = Adafruit_CharLCD.Adafruit_CharLCD(lcd_rs, lcd_en, lcd_d4, lcd_d5, lcd_d6, lcd_d7, lcd_columns, lcd_rows)

# DHT sensor setup
sensor = Adafruit_DHT.DHT22
pin = 4  # GPIO pin for the DHT sensor

# Main loop
while True:
    # Read temperature from DHT sensor
    humidity, temperature = Adafruit_DHT.read_retry(sensor, pin)
    
    # Check if reading is successful
    if humidity is not None and temperature is not None:
        # Display temperature in Celsius and Fahrenheit
        lcd.clear()
        lcd.message(f'Temp: {temperature:.2f} C')
        lcd.message(f'Temp: {temperature*9/5 + 32:.2f} F')
        # Wait for 2 seconds before reading again
        time.sleep(2)
    else:
        print('Failed to read from DHT sensor')
        time.sleep(2)
```
