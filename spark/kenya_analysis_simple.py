#!/usr/bin/env python3

import csv
import statistics

def analyze_kenya_data():
    counties = []
    subcounties = []
    
    with open('kenya_subcounty_population.csv', 'r') as file:
        reader = csv.reader(file)
        for row in reader:
            if len(row) >= 4 and row[0] and not any(skip in row[0] for skip in ['County', 'Source:', 'https:', 'National/']):
                try:
                    location = row[0].strip()
                    population = int(row[1])
                    area = float(row[2])
                    density = float(row[3])
                    
                    if location.startswith(' '):
                        subcounties.append({'name': location.strip(), 'pop': population, 'area': area, 'density': density})
                    else:
                        counties.append({'name': location, 'pop': population, 'area': area, 'density': density})
                except:
                    continue
    
    print("=== KENYA POPULATION ANALYSIS REPORT ===\n")
    
    print(f"Dataset Overview:")
    print(f"Counties: {len(counties)}")
    print(f"Subcounties: {len(subcounties)}")
    
    # County statistics
    county_pops = [c['pop'] for c in counties]
    print(f"\nCounty Statistics:")
    print(f"Total Population: {sum(county_pops):,}")
    print(f"Average Population: {statistics.mean(county_pops):,.0f}")
    print(f"Max Population: {max(county_pops):,}")
    print(f"Min Population: {min(county_pops):,}")
    
    # Top 5 counties by population
    top_counties = sorted(counties, key=lambda x: x['pop'], reverse=True)[:5]
    print(f"\nTop 5 Most Populous Counties:")
    for i, county in enumerate(top_counties, 1):
        print(f"{i}. {county['name']}: {county['pop']:,}")
    
    # Highest density areas
    all_areas = counties + subcounties
    high_density = sorted(all_areas, key=lambda x: x['density'], reverse=True)[:5]
    print(f"\nTop 5 Highest Density Areas:")
    for i, area in enumerate(high_density, 1):
        print(f"{i}. {area['name']}: {area['density']:,.0f} per sq km")
    
    # Outliers
    mean_density = statistics.mean([a['density'] for a in all_areas])
    outliers = [a for a in all_areas if a['density'] > 5000]
    print(f"\nHigh Density Outliers (>5000 per sq km): {len(outliers)}")
    for outlier in outliers[:3]:
        print(f"- {outlier['name']}: {outlier['density']:,.0f}")
    
    return counties, subcounties

if __name__ == "__main__":
    counties, subcounties = analyze_kenya_data()