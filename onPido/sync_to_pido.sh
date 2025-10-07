#!/usr/bin/env bash

# dirtily you can add "--dry-run" or any valid rsync option to the script

rsync -vahz --update ./weatherstation/ mofrim@pido.local:~/weatherstation $1
