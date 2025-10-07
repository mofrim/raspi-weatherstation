#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import time
import board as board
import busio as busio
import adafruit_bmp280  # temp and pressure
import adafruit_si7021  # humidity (and temp)
from cysystemd.daemon import notify, Notification


if __name__ == '__main__':

    i2c = busio.I2C(board.SCL, board.SDA)
    bmp280 = adafruit_bmp280.Adafruit_BMP280_I2C(i2c, address=0x76)
    si7021 = adafruit_si7021.SI7021(i2c, address=0x40)

    print('Starting up ...')
    time.sleep(5)
    print('Startup complete')
    notify(Notification.READY)

    BUFSIZE = 1
    with open('/home/mofrim/weatherstation/data.log', 'a', buffering=BUFSIZE) \
            as logfile:
        while True:
            werte = []

            werte.append(bmp280.temperature)
            werte.append(bmp280.pressure)
            werte.append(si7021.relative_humidity)
            werte.append(si7021.temperature)

            # temp, p
            out = f"{werte[0]:.2f},{werte[1]:.2f},{werte[2]:.2f},{werte[3]:.2f}\n"
            t = time.localtime()
            current_time = time.strftime("\"%Y-%m-%d %H:%M:%S\"", t)
            out = current_time + "," + out

            # DEBUG
            print(out)

            logfile.write(out)
            logfile.flush()

            time.sleep(5)
