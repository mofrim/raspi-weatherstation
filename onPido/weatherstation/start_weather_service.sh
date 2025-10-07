#!/usr/bin/env bash

touch /home/mofrim/weatherstation/data.log
systemctl --user start weather
