# Step 1: Use a lightweight Python image
FROM python:3.11-slim

# Step 2: Set working directory
WORKDIR /app

# Step 3: Copy only requirements first (better caching)
COPY requirements.txt .

# Step 4: Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Step 5: Copy all code into container
COPY . .

# Step 6: Expose the port
EXPOSE 5000

# Step 7: Default command (run the app)
CMD ["python", "app.py"]
