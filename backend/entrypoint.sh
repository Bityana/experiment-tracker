#!/bin/sh
set -e
# wait-for-db logic could go here
flask db upgrade
exec "$@"
