import java.io.IOException;
import org.apache.hadoop.io.Text;
import org.apache.hadoop.mapreduce.Reducer;

public class PopulationReducer extends Reducer<Text, Text, Text, Text> {
    
    @Override
    public void reduce(Text key, Iterable<Text> values, Context context) 
            throws IOException, InterruptedException {
        
        long totalPopulation = 0;
        double totalArea = 0;
        int count = 0;
        long maxPopulation = 0;
        long minPopulation = Long.MAX_VALUE;
        String maxLocation = "";
        String minLocation = "";
        
        for (Text value : values) {
            String[] parts = value.toString().split(":");
            if (parts.length >= 4) {
                String location = parts[0];
                long population = Long.parseLong(parts[1]);
                double area = Double.parseDouble(parts[2]);
                
                totalPopulation += population;
                totalArea += area;
                count++;
                
                if (population > maxPopulation) {
                    maxPopulation = population;
                    maxLocation = location;
                }
                
                if (population < minPopulation) {
                    minPopulation = population;
                    minLocation = location;
                }
            }
        }
        
        if (count > 0) {
            double avgPopulation = (double) totalPopulation / count;
            double avgDensity = totalPopulation / totalArea;
            
            String result = String.format(
                "Total_Pop:%d|Avg_Pop:%.0f|Count:%d|Max:%s(%d)|Min:%s(%d)|Avg_Density:%.2f",
                totalPopulation, avgPopulation, count, 
                maxLocation, maxPopulation, minLocation, minPopulation, avgDensity
            );
            
            context.write(key, new Text(result));
        }
    }
}