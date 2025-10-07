#!/usr/bin/env bash
set -e
apt-get update -y
apt-get install -y python3 python3-venv python3-pip git awscli curl

mkdir -p /home/ubuntu/repo
chown ubuntu:ubuntu /home/ubuntu/repo
