#!/bin/bash

# MapReduce Compilation and Execution Script

echo "Compiling MapReduce job..."

# Set Hadoop classpath
export HADOOP_CLASSPATH=$JAVA_HOME/lib/tools.jar

# Compile Java files
cd mapreduce
javac -classpath $(hadoop classpath) *.java

# Create JAR file
jar cf population.jar *.class

echo "MapReduce job compiled successfully!"

# Run the job
echo "Running MapReduce job..."
hadoop jar population.jar PopulationDriver /user/input/kenya_subcounty_population.csv /user/output/population_stats

# View results
echo "Job completed! Viewing results..."
hdfs dfs -cat /user/output/population_stats/part-r-00000