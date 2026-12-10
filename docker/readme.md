# Docker - Build and Usage 

* Docker command below are to build and use this specific repo and not generally valid for any Docker project
* Install **Docker Desktop** from https://docs.docker.com/   
* Go to root-dir of this repo (relative paths used during build)

## 1. Build image 
```
docker build --no-cache -t flunet-minidash:v0.0.0 -f docker/v2/Dockerfile .
docker build            -t flunet-minidash:v0.0.0 -f docker/v2/Dockerfile .
```

## 2. Usage 

### 2.1 Creates container from image and start
```
# specify a MAINTENANCE_CODE if you want to use the 'maintenance page'
docker run -d -p 50112:8501 --name flunet-minidash -e DEPLOY_MODE="docker" -v flunet_data:/data  flunet-minidash:v0.0.0

```
### 2.2 Local check/usage in browser 
http://localhost:50111  

### 2.3 Stop container
```
docker stop flunet-minidash
```

## 3. Clean-up

### 3.1 Remove container
```
docker rm -f flunet-minidash
```

### 3.2 Erase image
```
docker rmi flunet-minidash:v0.0.0
```

