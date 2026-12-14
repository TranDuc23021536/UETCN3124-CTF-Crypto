FROM ubuntu:22.04
ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update && apt-get install -y python3 python3-pip git build-essential libgmp-dev libmpfr-dev libmpc-dev lsb-release tree && rm -rf /var/lib/apt/lists/*
RUN pip3 install pycryptodome gmpy2 sympy
WORKDIR /work
