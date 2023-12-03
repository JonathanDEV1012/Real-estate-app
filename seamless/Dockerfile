FROM python:3.10-slim as base
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1

FROM base as builder
COPY requirements.txt requirements.txt
RUN apt-get update && apt-get upgrade -y && apt-get install -y \
    libpq-dev \
    gcc  && pip install --prefix=/install -r requirements.txt && apt-get remove -y \
    gcc \  
    && rm -rf /var/lib/apt/lists/* \
    && apt-get autoremove -y \
    && apt-get clean


FROM base
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1
RUN apt-get update && apt-get install --no-install-recommends -y \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/* \
    && apt-get autoremove -y \
    && apt-get clean \
    && mkdir /code
COPY --from=builder /install /usr/local    
WORKDIR /code
ADD . /code/
COPY entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh


