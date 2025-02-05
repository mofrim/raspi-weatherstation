#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import time
import deps.board as board
import deps.busio as busio
import deps.adafruit_bmp280 as adafruit_bmp280
from enum import Enum
from dataclasses import dataclass
import systemd.daemon
from pathlib import Path
from typing import Union, Optional


class SizeUnit(Enum):
    BYTES = 1
    KB = 1024
    MB = 1024 * 1024
    GB = 1024 * 1024 * 1024


# The @ dataclass decorator in Python is a convenient way to automatically add
# generated special methods like __init__(), __repr__(), __eq__() to classes
# that primarily store data. It was introduced in Python 3.7 to reduce the
# boilerplate code needed for creating classes that mainly hold data.
@dataclass
class FileSize:
    bytes: int

    def to_unit(self, unit: SizeUnit) -> float:
        return self.bytes / unit.value

    def format(self, unit: SizeUnit) -> str:
        return f"{self.to_unit(unit):.2f} {unit.name}"


class FileSizeMonitor:
    def __init__(self, file_path: Union[str, Path]) -> None:
        self.file_path = Path(file_path)
        self._validate_file()

    def _validate_file(self) -> None:
        if not self.file_path.exists():
            raise FileNotFoundError(f"File not found: {self.file_path}")
        if not self.file_path.is_file():
            raise ValueError(f"Path is not a file: {self.file_path}")

    def get_size(self) -> FileSize:
        return FileSize(self.file_path.stat().st_size)

    def monitor(self, interval_seconds: float = 5.0,
                unit: SizeUnit = SizeUnit.MB,
                callback: Optional[callable] = None) -> None:
        """
        Monitor file size continuously.

        Args:
            interval_seconds: Time between checks in seconds
            unit: Unit to display size in
            callback: Optional function to call with each size reading
        """
        try:
            while True:
                size = self.get_size()
                formatted_size = size.format(unit)
                print(f"Current size: {formatted_size}")

                if callback:
                    callback(size)

                time.sleep(interval_seconds)

        except KeyboardInterrupt:
            print("\nMonitoring stopped.")


def main():
    logfile = FileSizeMonitor("./data.log")
    logfile.monitor()


def oldmain():
    i2c = busio.I2C(board.SCL, board.SDA)
    bmp280 = adafruit_bmp280.Adafruit_BMP280_I2C(i2c, address=0x76)

    print('Starting up ...')
    time.sleep(5)
    print('Startup complete')
    # Tell systemd that our service is ready
    systemd.daemon.notify('READY=1')

    BUFSIZE = 1
    logfile = open('/home/frido/Projects/weatherstation/data.log', 'a',
                   buffering=BUFSIZE)

    while True:
        werte = []

        werte.append(bmp280.temperature)
        werte.append(bmp280.pressure)

        # temp, p
        out = "{:.2f},{:.2f}\n".format(werte[0], werte[1])
        t = time.localtime()
        current_time = time.strftime("\"%Y-%m-%d %H:%M:%S\"", t)
        out = current_time + "," + out

        # DEBUG
        print(out)

        logfile.write(out)
        logfile.flush()
        time.sleep(20)

    logfile.close()


if __name__ == '__main__':
    main()
