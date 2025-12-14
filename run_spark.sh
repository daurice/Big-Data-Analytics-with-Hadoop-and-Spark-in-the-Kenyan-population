#!/bin/bash

# Spark Job Execution Script

echo "Running Spark analysis on Kenya population data..."

# Create output directory
mkdir -p output

# Run Spark job
spark-submit \
    --master local[*] \
    --driver-memory 2g \
    --executor-memory 1g \
    spark/kenya_population_analysis.py

echo "Spark analysis completed!"
echo "Check output directory for results."