# Docker - Build and Usage 

* Docker command below are to build and use this specific repo and not generally valid for any Docker project
* Install **Docker Desktop** from https://docs.docker.com/   
* Go to root-dir of this repo (relative paths used during build)

## 1. Build image 
```
docker build --no-cache -t flunet-explorer:v0.0.0 -f docker/v2/Dockerfile .
docker build            -t flunet-explorer:v0.0.0 -f docker/v2/Dockerfile .
```

## 2. Usage 

### 2.1 Creates container from image and start
```
docker run -d -p 50115:8501 --name flunet-explorer -e DEPLOY_MODE="data-service" -v flunet_data:/data  flunet-explorer:v0.0.0
```
### 2.2 Local check/usage in browser 
http://localhost:50115  

### 2.3 Stop container
```
docker stop flunet-explorer
```



