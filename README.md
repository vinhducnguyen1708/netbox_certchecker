# 1. Thực hiện Build code trên máy desktop
- Truy cập vào thư mục netbox_certchecker
```sh
cd netbox_certchecker
```
- Thực hiện build code:
```sh
python -m build --sdist
```
# 1. Thực hiện Build code trên máy desktop
- Thực hiện build docker image
```sh
docker build -f .\netbox.dockerfile -t netboxcommunity/netbox:v4.4-3.4.0-vinhnd2.2x  . --progress=plain 
```
- Thực hiện save lại docker image
```sh
docker save netboxcommunity/netbox:v4.4-3.4.0-vinhnd2.24 -o netbox-vinhnd2-2x.tar
```

# Thực hiện Deploy
- Copy file docker image vào máy chủ **10.202.6.3**
- Thực hiện load image
```sh
docker load -i netbox-vinhnd2-2x.tar
```
- Truy cập vào thư mục chứa docker-compose
```sh
cd /docker/netbox/netbox-docker
```
- Down cụm nexbox
```sh
docker compose down
```
- Edit lại phiên bản trong docker compose
```yaml
services:
  netbox: &netbox
    image: docker.io/netboxcommunity/netbox:${VERSION-v4.4-3.4.0}-vinhnd2.x
    depends_on:
      - redis
      - redis-cache
    env_file: env/netbox.env
    user: "unit:root"
    ports:
      - 8080:8080
    healthcheck:
      test: curl -f http://localhost:8080/login/ || exit 1
      start_period: 90s
      timeout: 3s
      interval: 15s
    volumes:
      - ./configuration:/etc/netbox/config:z,ro
      - netbox-media-files:/opt/netbox/netbox/media:rw
      - netbox-reports-files:/opt/netbox/netbox/reports:rw
      - netbox-scripts-files:/opt/netbox/netbox/scripts:rw
.......
```
- Thực hiện khởi động APP
```sh
docker compose up -d
```
- Truy cập kiểm tra dịch vụ
```sh
http://10.202.6.3:8080
```