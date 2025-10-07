# new version of pido-weatherstation data visualization

import datetime as dt
from datetime import timedelta
import argparse
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.dates as mdates


def readData(filename='./data.log'):
    """Read data from data file."""
    headers = ['time', 'temp', 'p', 'relhum', 'temp2']
    dtypes = {'time': 'str', 'temp': 'float',
              'p': 'float', 'relhum': 'float', 'temp2': 'float'}
    parse_dates = ['time']
    data = pd.read_csv('./data.log', sep=',', header=None, names=headers,
                       dtype=dtypes, parse_dates=parse_dates)
    return np.array(data)


def plotData(data, startdate):
    """Simply plot the data."""
    plt.xkcd()

    fig, axes = plt.subplots(3, 1, sharex=True, figsize=(12, 19),
                             tight_layout=True)

    # only show the data starting from 'startdate'
    data[:, 0] = data[:, 0].astype(np.int64)
    data[:, 0] = pd.to_datetime(data[:, 0])
    dataslice = data[data[:, 0] > startdate]

    axes[0].plot(dataslice[:, 0], dataslice[:, 1],
                 label="TempBMP [C]", color="red")
    axes[0].plot(dataslice[:, 0], dataslice[:, 4],
                 label="TempSI [C]", color="red", linestyle="--")
    axes[0].text(dataslice[-1, 0], dataslice[-1, 1] + 0.01,
                 s="{}".format(dataslice[-1, 1]),
                 bbox=dict(facecolor='red', alpha=0.5))
    axes[0].legend(loc=2)

    # FIXME: find i way for some kind of automatic best positioning of the
    # legend and the final value label

    axes[1].plot(dataslice[:, 0], dataslice[:, 2], label="Druck [hPa]")
    axes[1].text(dataslice[-1, 0], dataslice[-1, 2] + 0.01,
                 s="{}".format(dataslice[-1, 2]),
                 bbox=dict(facecolor='cornflowerblue', alpha=0.5))
    axes[1].legend(loc=0)

    axes[2].plot(dataslice[:, 0], dataslice[:, 3], label="rel. Feuchte [%]")
    axes[2].text(dataslice[-1, 0], dataslice[-1, 3] + 0.1,
                 s=f"{dataslice[-1, 3]}",
                 bbox=dict(facecolor='green', alpha=0.5))
    axes[2].legend(loc=2)

    # set xy-Axis formats
    myFmt = mdates.DateFormatter('%d.%m. %H:%M')
    axes[1].xaxis.set_major_formatter(myFmt)
    axes[1].yaxis.set_major_formatter('{x:.1f}')

    plt.show()


def main():
    STARTDATE = pd.Timestamp("2022-06-30 00:00:00")

    # parse cmdline arguments
    parser = argparse.ArgumentParser(description='Weatherstation plotting API')

    parser.add_argument('-s', dest='startdate', type=pd.Timestamp,
                        help='starting date, format example: \
                        "2022-06-17 00:00:00"')
    parser.add_argument('-t', '--today', action="store_true",
                        help='show graphs for today')
    parser.add_argument('-d', '--days', type=int, metavar='N',
                        help='show graphs for last N days')

    args = parser.parse_args()

    if args.startdate:
        startdate = args.startdate
    elif args.today:
        print("showing data for today...")
        startdate = pd.Timestamp(dt.date.today())
    elif args.days:
        today = pd.Timestamp(dt.date.today())
        startdate = today - timedelta(days=args.days)
    else:
        startdate = STARTDATE

    data = readData()
    plotData(data, startdate)


if __name__ == '__main__':
    main()
