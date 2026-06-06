import os
from PIL import Image

artifacts_dir = r"C:\Users\Kalaiarasu\.gemini\antigravity\brain\446d47f4-bdf8-4bd0-880e-ff88905ca9fc"
media_1_path = os.path.join(artifacts_dir, "media__1780508690793.jpg")
media_2_path = os.path.join(artifacts_dir, "media__1780508690804.jpg")

def profile_image(path, name):
    with Image.open(path) as img:
        img_gray = img.convert('L')
        width, height = img_gray.size
        pixels = list(img_gray.getdata())
        
        # Calculate row means
        row_means = []
        for y in range(height):
            row_pixels = pixels[y * width : (y + 1) * width]
            row_mean = sum(row_pixels) / width
            row_means.append(row_mean)
            
        print(f"\n=== Row Brightness Profile for {name} ===")
        for i in range(0, height, 32):
            chunk = row_means[i:i+32]
            chunk_mean = sum(chunk) / len(chunk)
            chunk_min = min(chunk)
            chunk_max = max(chunk)
            print(f"Rows {i:4d} - {min(i+31, height-1):4d}: mean={chunk_mean:.1f}, min={chunk_min:.1f}, max={chunk_max:.1f}")

profile_image(media_1_path, "Media 1 (Praneshwaran - Beige Shirt)")
profile_image(media_2_path, "Media 2 (Kalaiarasu - Green Shirt)")
