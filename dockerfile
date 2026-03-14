FROM python:3.13-slim
WORKDIR /srv
COPY requirements.txt /srv
RUN pip install --no-cache-dir -r requirements.txt 
COPY . /srv
EXPOSE 8501
CMD ["streamlit", "run", "dashboard/streamlit_dash.py", "--server.port=8501", "--server.address=0.0.0.0"]