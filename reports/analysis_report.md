# Kenya Population Analysis Report

## Executive Summary

This report presents a comprehensive analysis of Kenya's demographic data using Hadoop MapReduce and Apache Spark technologies. The dataset contains population, land area, and population density information for 47 counties and 290 subcounties across Kenya.

## Dataset Overview

**Source**: 2019 Kenya Population and Housing Census Volume I
**Total Records**: 337 (47 counties + 290 subcounties)
**National Population**: 47,564,296
**Total Land Area**: 580,876.3 sq km
**National Density**: 82 people per sq km

## Key Findings

### 1. Population Distribution

**Top 5 Most Populous Counties:**
1. Nairobi City: 4,397,073 (9.2% of national population)
2. Kiambu: 2,417,735 (5.1%)
3. Nakuru: 2,162,202 (4.5%)
4. Kakamega: 1,867,579 (3.9%)
5. Bungoma: 1,670,570 (3.5%)

**Least Populous Counties:**
- Lamu: 143,920
- Tana River: 315,943
- Samburu: 310,327

### 2. Population Density Analysis

**Highest Density Areas:**
1. Mathare (Nairobi): 68,941 people per sq km
2. Kamukunji (Nairobi): 25,455 people per sq km
3. Makadara (Nairobi): 16,150 people per sq km
4. Kibra (Nairobi): 15,311 people per sq km
5. Dagoretti (Nairobi): 14,908 people per sq km

**Urban vs Rural Pattern:**
- 15 areas have density > 5,000 people per sq km (all urban centers)
- 89% of areas have density < 1,000 people per sq km (rural/semi-rural)

### 3. Geographic Insights

**Large Sparsely Populated Areas:**
- Turkana: 926,976 people across 68,232.9 sq km (14 people per sq km)
- Marsabit: 459,785 people across 7,944.1 sq km (6 people per sq km)
- Garissa: 841,353 people across 44,736 sq km (19 people per sq km)

### 4. Regional Patterns

**Central Kenya (High Density):**
- Nairobi and surrounding counties show extreme urbanization
- Average density > 400 people per sq km
- Economic hub with service industries

**Northern Kenya (Low Density):**
- Pastoral communities with large land areas
- Average density < 20 people per sq km
- Arid and semi-arid lands (ASALs)

**Western Kenya (Moderate-High Density):**
- Agricultural regions with moderate to high density
- Counties like Kakamega, Bungoma show 500+ people per sq km
- Fertile lands supporting larger populations

## Technical Implementation

### MapReduce Job
- **Mapper**: Processes CSV data, categorizes counties vs subcounties
- **Reducer**: Aggregates statistics (total, average, min, max population)
- **Output**: Summary statistics by location type

### Spark Analysis
- **Data Cleaning**: Filtered headers, empty rows, malformed data
- **Transformations**: Type conversion, location categorization
- **Analytics**: Population statistics, density analysis, outlier detection
- **Performance**: Optimized with adaptive query execution

## Interesting Trends and Outliers

### 1. Urban Concentration
- Nairobi metropolitan area contains 12% of Kenya's population in <1% of land area
- Extreme population density gradient from urban centers to rural areas

### 2. Demographic Transition
- Coastal counties (Mombasa, Kilifi) show mixed urban-rural patterns
- Northern counties maintain traditional pastoral low-density settlement

### 3. Economic Geography
- High-density areas correlate with economic activity centers
- Agricultural regions show moderate density with seasonal variations

### 4. Infrastructure Implications
- Ultra-high density areas (>10,000/sq km) face infrastructure strain
- Sparse areas require different service delivery models

## Recommendations

1. **Urban Planning**: Address infrastructure needs in high-density Nairobi subcounties
2. **Rural Development**: Improve connectivity and services in northern sparse regions
3. **Resource Allocation**: Tailor government services based on density patterns
4. **Economic Development**: Leverage population concentrations for industrial development

## Technical Notes

- Data processed using Hadoop HDFS for distributed storage
- MapReduce job handles large-scale aggregation efficiently
- Spark provides interactive analysis capabilities
- Results validated against official census figures

---
*Report generated using Big Data Analytics with Hadoop and Spark*