#!/bin/bash
# usage: bash switch.sh green (or blue)
CONF=~/swdesign/hw2-deploy/default.conf
echo "before: $(curl -s localhost:8080/health)"
if docker exec proxy wget -qO- -T 2 http://$1:5000/health | grep -q '"ok"'; then
  sed -i "s#http://[a-z]*:5000#http://$1:5000#" $CONF
  docker exec proxy nginx -s reload > /dev/null 2>&1
  sleep 0.5
  echo "switched to $1"
  echo "after:  $(curl -s localhost:8080/health)"
else
  echo "health check failed: keep current target"
fi
