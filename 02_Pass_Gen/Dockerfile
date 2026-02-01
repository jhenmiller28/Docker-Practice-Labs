FROM python:3.10-slim 

WORKDIR /app

# 2. CAMBIO IMPORTANTE: Aquí copiamos el archivo NUEVO
# y el nombre para usar docker run app-(gen_pass)
COPY gen_pass.py .

# 3. Y aquí ejecutamos el archivo NUEVO
CMD ["python", "gen_pass.py"]