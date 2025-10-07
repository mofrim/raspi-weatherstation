#/usr/bin/env bash

journalctl --user-unit weather.service -xe
systemctl --user status weather
