#!/usr/bin/env bash

OLD_PWD=$PWD
WEATHERDIR=/home/frido/c0de/mixedProjisAndStuff/pidoWeatherstation
REMOTE_WEATHERDIR=/home/mofrim/weatherstation
DAYS=3

if [ $# -eq 1 ]
then
    DAYS=$1
fi

cd $WEATHERDIR
# scp frido@pido.local:$REMOTE_WEATHERDIR/data.log .
rsync -vae ssh mofrim@pido.local:$REMOTE_WEATHERDIR/data.log .

# Wayland needs QT_QPA_PLATFORM=xcb for matplotlib
# Default: display weatherdata for last 3 days
nix-shell --run "QT_QPA_PLATFORM=wayland python3 ./raspi-weatherstation.py -d $DAYS"

cd $OLD_PWD
