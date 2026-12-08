# DockerFile 실습

## 실습 목적
Dockerfile을 작성하고 Docker 이미지를 빌드하여
FastAPI 웹 애플리케이션을 실행하는 실습이다.

## 개발 환경
- Python 3.12
- Docker Desktop
- FastAPI
- Uvicorn

## 프로젝트 구성
- app.py: 웹 애플리케이션
- Dockerfile: Docker 이미지 빌드 설정

## 실행 방법

```bash
docker build -t mywebapp .
docker run -d --name myweb-container -p 8089:8000 mywebapp
```

## 접속 주소
http://localhost:8089

## 실습 결과
Docker 이미지 빌드 및 컨테이너 실행에 성공하였다.
웹 페이지에서 학번과 이름이 정상적으로 출력되었으며,
HTTP 200 OK 응답을 확인하였다.
