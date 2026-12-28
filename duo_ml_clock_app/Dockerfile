# preinstalled image with uv and python 3.13
FROM ghcr.io/astral-sh/uv:python3.13-alpine

WORKDIR /app

#to copy the project files
COPY project.toml uv.lock* ./


#to install the dependencies
RUN uv sync --frozen


#copy the application
COPY . . 

#exposing FastAPI port
EXPOSE 8000

#run the app using uv
CMD ["uv", "run", "python", "main.py"]

