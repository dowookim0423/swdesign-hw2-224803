# swdesign-hw2-224803 : 좌석 예약 API 릴리스 자동화와 블루그린 배포

- API: GET /health (상태, 판 번호), GET /seats (빈 좌석 목록)
- 이미지: ghcr.io/dowookim0423/swdesign-hw2-224803:<태그>
- 기능 깃발: v0.2.0에서 FEATURE_OUTLET=on 이면 /seats 에 콘센트 여부(outlet) 표시

## 1. 릴리스
    git tag v0.2.0
    git push origin v0.2.0
v* 태그를 push하면 release.yml이 test 잡을 실행하고, 통과했을 때만
release 잡이 이미지를 빌드해 ghcr.io에 같은 태그로 올린다.

## 2. 컨테이너 실행
    IMG=ghcr.io/dowookim0423/swdesign-hw2-224803
    docker network create hw2net
    docker run -d --name blue  --network hw2net -p 8081:5000 $IMG:v0.1.0
    docker run -d --name green --network hw2net -p 8082:5000 -e FEATURE_OUTLET=off $IMG:v0.2.0
    mkdir -p ~/swdesign/hw2-deploy
    printf 'server {\n    listen 80;\n    location / {\n        proxy_pass http://blue:5000;\n    }\n}\n' > ~/swdesign/hw2-deploy/default.conf
    docker run -d --name proxy --network hw2net -p 8080:80 -v ~/swdesign/hw2-deploy:/etc/nginx/conf.d:ro nginx:alpine

## 3. 전환 (blue -> green)
    bash switch.sh green        # green /health 가 ok 일 때만 nginx 대상 변경
    bash switch_test.sh green   # 전환 중 0.2초 간격 25회 요청, 실패 수 출력
    bash replace_test.sh        # 비교: 같은 포트(8090)에서 컨테이너 교체

## 4. 되돌리기 (green -> blue)
    time bash switch.sh blue

## 기능 깃발 켜기/끄기 (이미지 재빌드 없음)
    docker rm -f green
    docker run -d --name green --network hw2net -p 8082:5000 -e FEATURE_OUTLET=on $IMG:v0.2.0
    curl -s localhost:8082/seats
