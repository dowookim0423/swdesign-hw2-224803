#!/bin/bash
# 비교용: 같은 포트(8090)에서 컨테이너를 지우고 새로 띄우는 동안 측정
rm -f /tmp/codes.txt
( for i in $(seq 1 25); do
    curl -s -o /dev/null -w "%{http_code}\n" localhost:8090/health >> /tmp/codes.txt
    sleep 0.2
  done ) &
sleep 2
docker rm -f solo > /dev/null
docker run -d --name solo -p 8090:5000 ghcr.io/dowookim0423/swdesign-hw2-224803:v0.2.0 > /dev/null
wait
echo "codes: $(tr '\n' ' ' < /tmp/codes.txt)"
echo "fail: $(grep -vc '^200$' /tmp/codes.txt) / $(wc -l < /tmp/codes.txt)"
echo "after: $(curl -s localhost:8090/health)"
