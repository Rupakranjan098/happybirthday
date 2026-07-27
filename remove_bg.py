from PIL import Image
import sys

def remove_background(input_path, output_path, tolerance=30):
    try:
        img = Image.open(input_path).convert("RGBA")
        data = img.getdata()
        
        new_data = []
        # Get the color of the top-left pixel to use as the background color
        bg_color = data[0]
        
        for item in data:
            # Check if the pixel is close to the background color
            if abs(item[0] - bg_color[0]) <= tolerance and \
               abs(item[1] - bg_color[1]) <= tolerance and \
               abs(item[2] - bg_color[2]) <= tolerance:
                # Transparent pixel
                new_data.append((255, 255, 255, 0))
            else:
                new_data.append(item)
                
        img.putdata(new_data)
        img.save(output_path, "PNG")
        print("Success")
    except Exception as e:
        print(f"Error: {e}")

remove_background('assets/4.png', 'assets/4_transparent.png', tolerance=15)
