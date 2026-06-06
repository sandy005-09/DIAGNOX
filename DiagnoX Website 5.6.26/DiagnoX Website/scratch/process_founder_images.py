import os
from PIL import Image, ImageDraw

workspace_dir = r"d:\DiagnoX Startup\Website"
artifacts_dir = r"C:\Users\Kalaiarasu\.gemini\antigravity\brain\446d47f4-bdf8-4bd0-880e-ff88905ca9fc"

# Source paths
img_pj_path = os.path.join(workspace_dir, "assets", "images", "founder-pj.jpeg")
img_r_path = os.path.join(workspace_dir, "assets", "images", "founder-r.jpeg")
new_beige_path = os.path.join(artifacts_dir, "media__1780508690793.jpg")  # 4th founder (beige shirt)
new_green_path = os.path.join(artifacts_dir, "media__1780508690804.jpg")  # 3rd founder (green shirt)

# Output paths for preview and final assets
preview_path = os.path.join(workspace_dir, "scratch", "founders_preview.png")
out_k_path = os.path.join(workspace_dir, "assets", "images", "founder-k.jpeg")
out_p_path = os.path.join(workspace_dir, "assets", "images", "founder-p.jpeg")

# Card display dimensions in preview
CARD_W = 255
CARD_H = 300
ASPECT_RATIO = CARD_W / CARD_H  # 0.85

def get_cover_crop(img, aspect_ratio=ASPECT_RATIO):
    """
    Simulates CSS background-size: cover; background-position: center;
    Returns a cropped PIL Image with the target aspect ratio.
    """
    w, h = img.size
    img_ratio = w / h
    if img_ratio > aspect_ratio:
        # Image is wider than target aspect ratio -> clip sides
        new_w = int(h * aspect_ratio)
        left = (w - new_w) // 2
        return img.crop((left, 0, left + new_w, h))
    else:
        # Image is taller than target aspect ratio -> clip top/bottom
        new_h = int(w / aspect_ratio)
        top = (h - new_h) // 2
        return img.crop((0, top, w, top + new_h))

# Configurations for cropping the new images
# We will tweak these parameters to align the heads and zoom level.
# Head top is where the top of the hair is.
# Center X is the X position of the body center.
config = {
    "founder_3": {  # Kalaiarasu K (green shirt)
        "y_head": 320,      # top of the head in original
        "center_x": 384,    # x-center of face/body
        "box_h": 460        # crop height (smaller height = zoomed in)
    },
    "founder_4": {  # Praneshwaran SB (beige shirt)
        "y_head": 490,      # top of the head in original
        "center_x": 384,    # x-center of face/body
        "box_h": 460        # crop height (smaller height = zoomed in)
    }
}

def crop_new_founder(img_path, cfg):
    with Image.open(img_path) as img:
        w, h = img.size
        box_h = cfg["box_h"]
        box_w = int(box_h * ASPECT_RATIO)
        
        # Calculate Y bounds
        # We want the head top (y_head) to be exactly 17.5% of box_h below the crop top.
        y_top = cfg["y_head"] - int(0.175 * box_h)
        y_bottom = y_top + box_h
        
        # Calculate X bounds
        x_left = cfg["center_x"] - (box_w // 2)
        x_right = x_left + box_w
        
        # Handle out of bounds safely
        if x_left < 0:
            x_right -= x_left
            x_left = 0
        if x_right > w:
            x_left -= (x_right - w)
            x_right = w
        if y_top < 0:
            y_bottom -= y_top
            y_top = 0
        if y_bottom > h:
            y_top -= (y_bottom - h)
            y_bottom = h
            
        print(f"Cropping {os.path.basename(img_path)}: box_w={box_w}, box_h={box_h}, x=[{x_left}:{x_right}], y=[{y_top}:{y_bottom}]")
        return img.crop((x_left, y_top, x_right, y_bottom))

def generate_preview():
    # Load and crop/resize all 4 images to CARD_W x CARD_H
    # 1. Prapanjan (original)
    with Image.open(img_pj_path) as img_pj:
        card1 = get_cover_crop(img_pj).resize((CARD_W, CARD_H), Image.Resampling.LANCZOS)
        
    # 2. Rajkumar (original)
    with Image.open(img_r_path) as img_r:
        card2 = get_cover_crop(img_r).resize((CARD_W, CARD_H), Image.Resampling.LANCZOS)
        
    # 3. Kalaiarasu (new green cropped)
    card3_raw = crop_new_founder(new_green_path, config["founder_3"])
    card3 = card3_raw.resize((CARD_W, CARD_H), Image.Resampling.LANCZOS)
    
    # 4. Praneshwaran (new beige cropped)
    card4_raw = crop_new_founder(new_beige_path, config["founder_4"])
    card4 = card4_raw.resize((CARD_W, CARD_H), Image.Resampling.LANCZOS)
    
    # Create combined image (4 columns side-by-side with 10px spacing)
    spacing = 10
    total_w = (CARD_W * 4) + (spacing * 3)
    preview = Image.new("RGB", (total_w, CARD_H), (255, 255, 255))
    
    preview.paste(card1, (0, 0))
    preview.paste(card2, (CARD_W + spacing, 0))
    preview.paste(card3, ((CARD_W + spacing) * 2, 0))
    preview.paste(card4, ((CARD_W + spacing) * 3, 0))
    
    # Let's draw a red horizontal reference line at y = 53 (approx head top line for pj and r)
    draw = ImageDraw.Draw(preview)
    # We draw it across the whole width
    draw.line([(0, 53), (total_w, 53)], fill=(255, 0, 0), width=1)
    
    preview.save(preview_path)
    print(f"Alignment preview saved to {preview_path}")
    
    # Save the actual cropped images to assets/images
    card3_raw.save(out_k_path, "JPEG", quality=95)
    card4_raw.save(out_p_path, "JPEG", quality=95)
    print(f"Saved processed founder-k.jpeg and founder-p.jpeg to assets/images/")

if __name__ == "__main__":
    generate_preview()
