#!/usr/bin/env bash

OLD_PWD=$PWD
WEATHERDIR=/home/frido/c0de/mixedProjisAndStuff/pidoWeatherstation
REMOTE_WEATHERDIR=/home/mofrim/weatherstation
days_back=3
fetch_datalog="no"

function usage () {
  echo "usage: $0 [-n] [-d num_of_days_back]"
  echo "  -f fetch data.log from pido"
  echo "  -d number of days back to show, default: 3"
}

function is_numeric () {
	if [ -n "$(echo $1 | sed 's/[[:digit:]]*//')" ]; then
		echo "Err: days back can only be integers!" >&2
		echo ""
	fi
  echo "yo"
}

# TODO: use getops here and add option '-n' for not fetching data.log
while getopts "fd:" opt; do
  case $opt in
    f)
      fetch_datalog="yes"
      ;;
    d)
      if [ -z "$(is_numeric $OPTARG)" ]; then
        usage
        exit 1
      fi
      days_back=$OPTARG
      ;;
    \?)
      echo "Err: invalid option -$OPTARG" >&2
      usage
      exit 1
      ;;
    :)
      echo "Err: option -$OPTARG requires an argument" >&2
      usage
      exit 1
      ;;
  esac
done


cd $WEATHERDIR

if [ $fetch_datalog = "yes" ]; then
  echo "fetching data!"
  rsync --update -vae ssh mofrim@pido.local:$REMOTE_WEATHERDIR/data.log .
fi

# Wayland needs QT_QPA_PLATFORM=xcb for matplotlib
# Default: display weatherdata for last 3 days
nix-shell --run "QT_QPA_PLATFORM=wayland python3 ./raspi-weatherstation.py -d $days_back &> /dev/null"

cd $OLD_PWD
