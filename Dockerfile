# Use Python 3.12 on Alpine Linux as base image
FROM python:3.12-alpine

# Set working directory inside the container
WORKDIR /app

# Copy all project files into the container
COPY . .

# Install UV
RUN pip install uv

# Create virtual environment and install all dependencies
RUN uv venv && \
    uv sync --all-groups

# Run pytest using the virtual environment
RUN uv run pytest tests/

# Launch the project
CMD ["uv", "run", "python", "-m", "calculator.calculator"]