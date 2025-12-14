import java.io.IOException;
import java.util.StringTokenizer;
import org.apache.hadoop.io.IntWritable;
import org.apache.hadoop.io.LongWritable;
import org.apache.hadoop.io.Text;
import org.apache.hadoop.mapreduce.Mapper;

public class PopulationMapper extends Mapper<LongWritable, Text, Text, Text> {
    
    @Override
    public void map(LongWritable key, Text value, Context context) 
            throws IOException, InterruptedException {
        
        String line = value.toString();
        
        // Skip header lines and empty lines
        if (line.contains("County") || line.contains("Source:") || 
            line.contains("https:") || line.trim().isEmpty() || 
            line.contains("National/") || line.startsWith(",")) {
            return;
        }
        
        String[] fields = line.split(",");
        
        if (fields.length >= 4) {
            try {
                String location = fields[0].trim();
                String populationStr = fields[1].trim();
                String areaStr = fields[2].trim();
                String densityStr = fields[3].trim();
                
                // Skip if location is empty or contains only spaces
                if (location.isEmpty()) return;
                
                // Parse population
                long population = Long.parseLong(populationStr);
                double area = Double.parseDouble(areaStr);
                double density = Double.parseDouble(densityStr);
                
                // Determine if it's a county (no leading spaces) or subcounty (leading spaces)
                String type = location.startsWith(" ") ? "subcounty" : "county";
                String cleanLocation = location.trim();
                
                // Output: key=type, value=location:population:area:density
                String outputValue = cleanLocation + ":" + population + ":" + area + ":" + density;
                context.write(new Text(type), new Text(outputValue));
                
            } catch (NumberFormatException e) {
                // Skip malformed lines
            }
        }
    }
}