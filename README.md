# Big Data Analytics: Kenya Population Analysis

## Project Overview
This project demonstrates big data analytics using Hadoop MapReduce and Apache Spark to analyze Kenya's demographic data from the 2019 census.

## Dataset
- **Source**: Kenya Population and Housing Census 2019
- **File**: `kenya_subcounty_population.csv`
- **Records**: 337 (47 counties + 290 subcounties)
- **Fields**: Location, Population, Land Area, Population Density

## Project Structure
```
├── kenya_subcounty_population.csv    # Raw dataset
├── mapreduce/                        # MapReduce implementation
│   ├── PopulationMapper.java
│   ├── PopulationReducer.java
│   └── PopulationDriver.java
├── spark/                           # Spark implementation
│   ├── kenya_population_analysis.py
│   └── kenya_analysis_simple.py
├── reports/                         # Analysis reports
│   └── analysis_report.md
├── hdfs_upload.sh                   # HDFS upload script
├── compile_mapreduce.sh             # MapReduce compilation
└── run_spark.sh                     # Spark execution script
```

## Setup Instructions

### 1. HDFS Setup
```bash
# Upload dataset to HDFS
chmod +x hdfs_upload.sh
./hdfs_upload.sh
```

### 2. MapReduce Job
```bash
# Compile and run MapReduce job
chmod +x compile_mapreduce.sh
./compile_mapreduce.sh
```

### 3. Spark Analysis
```bash
# Run Spark analysis
chmod +x run_spark.sh
./run_spark.sh
```

## Key Analytics Performed

### MapReduce Job
- Population totals by county/subcounty
- Average population calculations
- Min/max population identification
- Population density aggregation

### Spark Analysis
- Data cleaning and transformation
- Statistical analysis (count, groupBy, averages)
- Outlier detection
- Trend identification
- Geographic pattern analysis

## Key Findings

1. **Urban Concentration**: Nairobi contains 9.2% of Kenya's population
2. **Density Extremes**: Range from 0.4 to 68,941 people per sq km
3. **Regional Patterns**: Clear urban-rural divide
4. **Geographic Distribution**: Northern counties sparsely populated

## Technologies Used
- **Hadoop HDFS**: Distributed data storage
- **MapReduce**: Large-scale data processing
- **Apache Spark**: Interactive data analysis
- **Java**: MapReduce implementation
- **Python**: Spark analysis scripts

## Output Files
- MapReduce results: `/user/output/population_stats/`
- Spark analysis: `output/cleaned_data/`
- Report: `reports/analysis_report.md`

## Requirements
- Hadoop 3.x
- Apache Spark 3.x
- Java 8+
- Python 3.x (for Spark analysis)

## Usage
1. Ensure Hadoop and Spark are properly configured
2. Run the setup scripts in order
3. Check output directories for results
4. Review the analysis report for insights