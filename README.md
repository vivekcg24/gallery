# Image Gallery - Complete Guide

A beautiful, responsive image gallery that automatically generates image lists and displays them with navigation capabilities.

## Features

✨ **Auto-Generated Image Lists**
- Automatically scans folders for images
- Generates image list directly in HTML
- No manual configuration needed

🎨 **Beautiful Design**
- Responsive grid layout
- Smooth animations and hover effects
- Dark mode with gradient background

⌨️ **Easy Navigation**
- Arrow keys (← →) or click buttons to browse
- Click images to view full-size
- ESC to close modal

📱 **Works Everywhere**
- Open directly as a file
- Deploy to GitHub Pages
- Works offline

## Quick Start

### 1. Add Images to Folders

Create folders in the gallery directory and add your images:

```
gallery/
├── index.html
├── blue_dress/
│   ├── photo1.jpg
│   ├── photo2.jpg
│   └── ...
├── maroon_saree/
│   ├── photo1.jpg
│   └── ...
└── pictures/
    ├── image1.jpeg
    └── ...
```

Supported formats: `.jpg`, `.jpeg`, `.png`, `.gif`, `.webp`

### 2. Generate Image List

Run the Python script to scan folders and update the HTML:

```bash
python3 generate-images.py
```

Output:
```
✓ Blue Dress: 11 images
✓ Maroon Saree: 4 images
✓ Orange Lehenga: 1 images
✓ Pictures: 7 images
✓ Updated embedded images in index.html

✅ Successfully generated images.json
Total galleries: 4
Total images: 23
```

### 3. View Your Gallery

**Option A: Open as File**
```bash
open index.html
```

**Option B: Run Web Server**
```bash
python3 -m http.server 8000
```
Then visit: `http://localhost:8000`

## File Structure

```
gallery/
├── README.md                    # This file
├── index.html                   # Main webpage (with embedded images)
├── images.json                  # Auto-generated image list (for reference)
├── generate-images.py           # Script to update image list
├── GOOGLE_DRIVE_SETUP.md       # Optional: Google Drive integration
├── blue_dress/                  # Image folder 1
│   ├── photo1.jpg
│   └── ...
├── maroon_saree/                # Image folder 2
│   ├── photo1.jpg
│   └── ...
└── pictures/                    # Image folder 3
    ├── image1.jpeg
    └── ...
```

## How It Works

### The Workflow

```
1. Add images to folders
   ↓
2. Run: python3 generate-images.py
   ↓
3. Script scans all folders
   ↓
4. Generates image list in HTML
   ↓
5. Open index.html to view gallery
   ↓
6. Gallery displays all images automatically
```

### What the Script Does

The `generate-images.py` script:
1. **Scans** all subfolders for image files
2. **Collects** paths of all supported image types
3. **Sorts** them alphabetically by folder and filename
4. **Generates** `images.json` with the complete list
5. **Embeds** the list directly in `index.html` for offline access
6. **Prints** a summary showing galleries and image counts

### Embedded Images in HTML

The script embeds images directly in the HTML file:

```javascript
const embeddedImages = {
    "Blue Dress": [
        "blue_dress/0E2A3801.jpg",
        "blue_dress/0E2A3846.jpg",
        ...
    ],
    "Maroon Saree": [
        "maroon_saree/0E2A3398.jpg",
        ...
    ],
    ...
};
```

This means:
- ✅ Gallery works offline
- ✅ No external file loading issues
- ✅ Single HTML file can be deployed anywhere
- ✅ Fast loading (no HTTP requests needed)

## Usage Examples

### Adding New Images

```bash
# 1. Copy images to a folder
cp ~/Downloads/vacation_photos/* gallery/vacation/

# 2. Update the gallery
python3 generate-images.py

# 3. Done! Refresh your browser and new images appear
```

### Creating New Gallery Section

```bash
# 1. Create a new folder
mkdir gallery/travel_2026

# 2. Add images to it
cp ~/Photos/trip/*.jpg gallery/travel_2026/

# 3. Update the gallery
python3 generate-images.py

# 4. New section "Travel 2026" automatically appears!
```

### Deleting Images

```bash
# 1. Remove images from folders
rm gallery/old_folder/photo.jpg

# 2. Update the gallery
python3 generate-images.py

# 3. Images removed from gallery
```

## Gallery Features

### Keyboard Navigation
- **←** / **→** Arrow keys - Browse images
- **ESC** - Close full-size view
- **Mouse** - Click buttons or images

### Image Display
- **Grid view** - Browse thumbnails by gallery
- **Full-size view** - Click any image to enlarge
- **Counter** - Shows current image number (e.g., "5 / 23")
- **Smooth transitions** - Animated between images

### Responsive Design
- Works on desktop, tablet, mobile
- Auto-adjusting grid layout
- Touch-friendly buttons

## Deploying to GitHub Pages

### Prerequisites
- Git repository initialized
- GitHub account

### Steps

1. **Push to GitHub**
```bash
git add .
git commit -m "Add image gallery"
git push origin main
```

2. **Enable GitHub Pages**
   - Go to your repository settings
   - Scroll to "Pages" section
   - Set source to `main` branch, `/root` folder
   - Save

3. **Access Your Gallery**
   - Visit: `https://yourusername.github.io/gallery/`
   - Gallery is now live! 🎉

### Important Notes for GitHub Pages

- Make sure to commit `index.html` with embedded images
- You can also commit `images.json` (optional, for reference)
- All image folders must be committed to GitHub
- Large images will increase repository size

## Troubleshooting

### Images Not Showing

**Problem:** Gallery is empty or shows "No images found"

**Solution:**
1. Check images are in the correct folders
2. Verify folder structure:
   ```bash
   ls blue_dress/    # Should show image files
   ```
3. Run the generator script:
   ```bash
   python3 generate-images.py
   ```
4. Check for errors in console (F12 in browser)

### Script Gives No Output

**Problem:** `python3 generate-images.py` produces no output

**Solution:**
1. Make sure you're in the gallery directory:
   ```bash
   cd /path/to/gallery
   ```
2. Check Python is installed:
   ```bash
   python3 --version
   ```
3. Try with explicit error output:
   ```bash
   python3 generate-images.py 2>&1
   ```

### Images Load Slowly

**Problem:** Gallery takes a long time to load

**Solutions:**
- Compress images (reduce file size)
- Use optimized formats (JPEG for photos, PNG for graphics)
- Close other browser tabs

### GitHub Pages Not Updating

**Problem:** Changes don't appear on GitHub Pages

**Solutions:**
1. Make sure you pushed the code:
   ```bash
   git push origin main
   ```
2. Run script before committing:
   ```bash
   python3 generate-images.py
   git add .
   git commit -m "Update gallery"
   git push
   ```
3. Wait a minute for GitHub to deploy
4. Hard refresh browser (Ctrl+Shift+R or Cmd+Shift+R)

## Advanced: Google Drive Integration

Want to load images directly from Google Drive instead of local folders?

See [GOOGLE_DRIVE_SETUP.md](GOOGLE_DRIVE_SETUP.md) for detailed instructions on:
- Creating a Google Apps Script
- Deploying as a web app
- Configuring folder IDs
- Loading images from Google Drive folders

## System Requirements

- **Python 3.x** - For running the generation script
- **Modern browser** - For viewing the gallery
- **Folder/file permissions** - To read image files

## Tips & Best Practices

### Image Organization

✅ **Good:**
```
gallery/
├── vacation_2025/
├── family_photos/
├── travel/
```

❌ **Avoid:**
```
gallery/
├── photos/
├── images/
├── pics/
```

### Folder Naming

- Use descriptive names: `blue_dress`, `maroon_saree`
- Use underscores for spaces: `my_vacation` (not `my vacation`)
- Avoid special characters: `!@#$%^&*()`

### Image File Names

- Use descriptive names: `sunset_beach.jpg` (good) vs `IMG_001.jpg` (bad)
- Gallery displays file names in the overlay
- Names should be meaningful

### File Size Optimization

Before adding images to gallery:

**Resize large images:**
```bash
# Using ImageMagick (if installed)
convert large_photo.jpg -resize 2000x2000 optimized_photo.jpg
```

**Compress images online:**
- tinypng.com
- compressimage.toolur.com

## File Reference

### index.html
Main webpage containing:
- HTML structure
- CSS styling
- JavaScript functionality
- Embedded image list

### generate-images.py
Python script that:
- Scans folders for images
- Generates images.json
- Updates embedded images in HTML
- Prints summary information

### images.json
Auto-generated JSON file containing:
- Image paths organized by gallery
- Used as backup/reference
- Not required for gallery to work

## License

This gallery is provided as-is for personal and commercial use.

## Support

Having issues? Try:
1. Check this README for troubleshooting
2. Review console errors (F12 in browser)
3. Run `python3 generate-images.py` again
4. Check folder/file permissions
5. Ensure images are in supported formats

---

**Last updated:** April 2026
**Gallery version:** 1.0
