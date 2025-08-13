# Docker & Docker Compose Lab

## Mục tiêu
- Làm quen với Docker và Docker Compose
- Triển khai hệ thống gồm: Python Web App, PostgreSQL và Redis
- Sử dụng LazyDocker để giám sát container

## Cấu trúc hệ thống
- Web: Python Flask App
- DB: PostgreSQL
- Cache: Redis
- Giám sát: LazyDocker

## Cách thực hiện
1. Cài Docker, Docker Compose, LazyDocker
2. `docker compose up --build`
3. Truy cập web: http://localhost:5000
4. Mở LazyDocker để giám sát
    