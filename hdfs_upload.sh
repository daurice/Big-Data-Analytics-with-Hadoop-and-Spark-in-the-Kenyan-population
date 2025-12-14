#!/bin/bash

# HDFS Upload Script for Kenya Population Dataset

echo "Starting HDFS upload process..."

# Create HDFS directories
echo "Creating HDFS directories..."
hdfs dfs -mkdir -p /user/input
hdfs dfs -mkdir -p /user/output

# Upload dataset to HDFS
echo "Uploading Kenya population dataset to HDFS..."
hdfs dfs -put kenya_subcounty_population.csv /user/input/

# Verify upload
echo "Verifying upload..."
hdfs dfs -ls /user/input/

echo "Dataset uploaded successfully to HDFS!"
echo "Input path: /user/input/kenya_subcounty_population.csv"
echo "Output path: /user/output/"