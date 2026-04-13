FROM node:20-bullseye

# Install Python and dependencies for rembg
RUN apt-get update && apt-get install -y \
    python3 \
    python3-pip \
    && rm -rf /var/lib/apt/lists/*

# Create app directory
WORKDIR /app

# Install python dependencies
COPY requirements.txt ./
RUN pip3 install --no-cache-dir -r requirements.txt

# Install Node dependencies
COPY server/package*.json ./server/
WORKDIR /app/server
RUN npm install

# Copy application code
WORKDIR /app
COPY . .

# Ensure upload/output directories exist
RUN mkdir -p /app/server/uploads /app/server/outputs

# Set environment variables
ENV PORT=8080
ENV PYTHON_PATH=python3

# Expose port
EXPOSE 8080

# Start command
WORKDIR /app/server
CMD ["node", "index.js"]
