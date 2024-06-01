# FROM python:3.10-slim as base
# ENV PYTHONUNBUFFERED=1 \
#     PYTHONDONTWRITEBYTECODE=1

# FROM base as builder
# COPY requirements.txt requirements.txt
# RUN apt-get update && apt-get upgrade -y && apt-get install -y \
#     libpq-dev \
#     gcc  && pip install --prefix=/install -r requirements.txt && apt-get remove -y \
#     gcc \  
#     && rm -rf /var/lib/apt/lists/* \
#     && apt-get autoremove -y \
#     && apt-get clean


# FROM base 
# --no-install-recommends
# FROM python:3.10-slim
# ENV PYTHONUNBUFFERED=1 \
#     PYTHONDONTWRITEBYTECODE=1
# COPY requirements.txt requirements.txt
# RUN apt-get update && apt-get install -y \
#     libpq-dev \
#     gcc  && pip3 install --prefix=/install -r requirements.txt && apt-get remove -y \
#     gcc \  
#     && rm -rf /var/lib/apt/lists/* \
#     && apt-get autoremove -y \
#     && apt-get clean \
#     && mkdir /code
# # COPY --from=builder /install /usr/local    
# WORKDIR /code
# ADD . /code/
# COPY entrypoint.sh /entrypoint.sh
# RUN chmod +x /entrypoint.sh


# PULL THE BASE IMAGE
FROM python:3.12.3

## SET ENVIRONMENT VARIABLES
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

WORKDIR /code
COPY requirements.txt .
COPY entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh

# INSTALL DEPENDENCIES
RUN pip install --upgrade pip
COPY requirements.txt .
RUN pip install -r requirements.txt

# COPY PROJECT
COPY . .
