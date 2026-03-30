# EECE430 Assignment 5 - Player List (Docker)

## How to run

### 1. Clone the repository
```
git clone https://github.com/mhmhdsharafeddine/EECE430SP25-26Mohamad-Sharafeddine.git
```
Then go to the cloned repository:
``` 
cd EECE430SP25-26Mohamad-Sharafeddine
```

### 2. Build Docker image
To build docker image run:
```
docker build -t assignment5-app .
```
You should be able to see the image in the docker desktop app.

### 3. Run container
To run container:
```
docker run -p 8000:8000 assignment5-app
```

You should be able to see the running contrainer in the docker desktop app.

Also you can delete or stop the docker container inside the desktop application in the containers page. 

### 4. Open in browser
```
http://localhost:8000
```