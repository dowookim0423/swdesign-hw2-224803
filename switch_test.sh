#!/bin/bash
# usage: bash switch_test.sh green (or blue)
# 0.2초 간격으로 8080에 25번 요청하는 동안 switch.sh로 전환
rm -f /tmp/codes.txt
( for i in $(seq 1 25); do
    curl -s -o /dev/null -w "%{http_code}\n" localhost:8080/health >> /tmp/codes.txt
    sleep 0.2
  done ) &
sleep 2
bash switch.sh $1
wait
echo "codes: $(tr '\n' ' ' < /tmp/codes.txt)"
echo "fail: $(grep -vc '^200$' /tmp/codes.txt) / $(wc -l < /tmp/codes.txt)"
