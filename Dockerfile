FROM python:3.13.14

WORKDIR /app

COPY . /app

RUN pip install -r requirements.txt

EXPOSE 8501

# Remove app.py from the end and use the correct flags
CMD ["flask", "run", "--host=0.0.0.0", "--port=8501"]
