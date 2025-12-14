from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.types import *
import matplotlib.pyplot as plt
import seaborn as sns

# Initialize Spark Session
spark = SparkSession.builder \
    .appName("Kenya Population Analysis") \
    .config("spark.sql.adaptive.enabled", "true") \
    .getOrCreate()

# Define schema for the dataset
schema = StructType([
    StructField("location", StringType(), True),
    StructField("population", LongType(), True),
    StructField("land_area", DoubleType(), True),
    StructField("population_density", DoubleType(), True)
])

# Load and clean the dataset
def load_and_clean_data(file_path):
    # Read CSV file
    df = spark.read.option("header", "false").csv(file_path)
    
    # Filter out header rows and empty rows
    df_filtered = df.filter(
        ~col("_c0").contains("County") &
        ~col("_c0").contains("Source:") &
        ~col("_c0").contains("https:") &
        ~col("_c0").contains("National/") &
        ~col("_c0").startswith(",") &
        col("_c0").isNotNull() &
        (col("_c0") != "")
    )
    
    # Clean and transform data
    df_clean = df_filtered.select(
        trim(col("_c0")).alias("location"),
        col("_c1").cast("long").alias("population"),
        col("_c2").cast("double").alias("land_area"),
        col("_c3").cast("double").alias("population_density")
    ).filter(
        col("population").isNotNull() &
        col("land_area").isNotNull() &
        col("population_density").isNotNull() &
        (col("location") != "")
    )
    
    # Add location type (county vs subcounty)
    df_final = df_clean.withColumn(
        "location_type",
        when(col("location").startswith(" "), "subcounty").otherwise("county")
    ).withColumn(
        "location_clean",
        trim(col("location"))
    )
    
    return df_final

# Main analysis function
def analyze_population_data():
    # Load data
    df = load_and_clean_data("kenya_subcounty_population.csv")
    
    print("=== KENYA POPULATION ANALYSIS REPORT ===\n")
    
    # Basic statistics
    print("1. DATASET OVERVIEW")
    print(f"Total records: {df.count()}")
    df.groupBy("location_type").count().show()
    
    # Population statistics by type
    print("\n2. POPULATION STATISTICS BY LOCATION TYPE")
    pop_stats = df.groupBy("location_type").agg(
        sum("population").alias("total_population"),
        avg("population").alias("avg_population"),
        max("population").alias("max_population"),
        min("population").alias("min_population"),
        count("*").alias("count")
    )
    pop_stats.show()
    
    # Top 10 most populous counties
    print("\n3. TOP 10 MOST POPULOUS COUNTIES")
    counties_df = df.filter(col("location_type") == "county")
    top_counties = counties_df.orderBy(col("population").desc()).limit(10)
    top_counties.select("location_clean", "population", "land_area", "population_density").show()
    
    # Top 10 most populous subcounties
    print("\n4. TOP 10 MOST POPULOUS SUBCOUNTIES")
    subcounties_df = df.filter(col("location_type") == "subcounty")
    top_subcounties = subcounties_df.orderBy(col("population").desc()).limit(10)
    top_subcounties.select("location_clean", "population", "land_area", "population_density").show()
    
    # Population density analysis
    print("\n5. POPULATION DENSITY ANALYSIS")
    density_stats = df.groupBy("location_type").agg(
        avg("population_density").alias("avg_density"),
        max("population_density").alias("max_density"),
        min("population_density").alias("min_density")
    )
    density_stats.show()
    
    # Highest density areas
    print("\n6. TOP 10 HIGHEST DENSITY AREAS")
    high_density = df.orderBy(col("population_density").desc()).limit(10)
    high_density.select("location_clean", "location_type", "population", "population_density").show()
    
    # Land area analysis
    print("\n7. LAND AREA ANALYSIS")
    area_stats = df.groupBy("location_type").agg(
        sum("land_area").alias("total_area"),
        avg("land_area").alias("avg_area"),
        max("land_area").alias("max_area"),
        min("land_area").alias("min_area")
    )
    area_stats.show()
    
    # Outlier detection
    print("\n8. OUTLIER ANALYSIS")
    
    # Population outliers (counties with population > 2 standard deviations from mean)
    county_stats = counties_df.select(
        avg("population").alias("mean_pop"),
        stddev("population").alias("std_pop")
    ).collect()[0]
    
    threshold = county_stats["mean_pop"] + 2 * county_stats["std_pop"]
    
    print(f"Counties with population > {threshold:.0f} (outliers):")
    outliers = counties_df.filter(col("population") > threshold)
    outliers.select("location_clean", "population").show()
    
    # Density outliers
    print("\n9. DENSITY OUTLIERS (> 5000 per sq km)")
    density_outliers = df.filter(col("population_density") > 5000)
    density_outliers.select("location_clean", "location_type", "population_density").show()
    
    # Regional patterns
    print("\n10. INTERESTING FINDINGS")
    
    # Urban vs rural pattern (high density areas)
    urban_areas = df.filter(col("population_density") > 1000).count()
    total_areas = df.count()
    print(f"High-density areas (>1000/sq km): {urban_areas} out of {total_areas} ({urban_areas/total_areas*100:.1f}%)")
    
    # Large but sparsely populated areas
    sparse_areas = df.filter((col("land_area") > 5000) & (col("population_density") < 50))
    print(f"\nLarge but sparsely populated areas (>5000 sq km, <50 people/sq km):")
    sparse_areas.select("location_clean", "land_area", "population_density").show()
    
    return df

# Run analysis
if __name__ == "__main__":
    df = analyze_population_data()
    
    # Save results for further analysis
    df.coalesce(1).write.mode("overwrite").option("header", "true").csv("output/cleaned_data")
    
    print("\nAnalysis complete! Cleaned data saved to output/cleaned_data")
    
    spark.stop()