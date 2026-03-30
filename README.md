# EECE430 Assignment 5 - Player List (Docker)

## How to run

### 1. Clone the repository
git clone https://github.com/<your-username>/EECE430SP25-26Mohamad-Sharafeddine.git
cd EECE430SP25-26Mohamad-Sharafeddine

### 2. Build Docker image
docker build -t assignment5-app .

### 3. Run container
docker run -p 8000:8000 assignment5-app

### 4. Open in browser
http://localhost:8000