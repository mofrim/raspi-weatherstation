#!/usr/bin/env bash

# dirtily you can add "--dry-run" or any valid rsync option to the script

rsync -vahz --update mofrim@pido.local:~/weatherstation . --exclude="**/venv" --exclude=".*" --exclude="data.log" $1
