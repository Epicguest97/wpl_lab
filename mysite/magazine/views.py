from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt

@csrf_exempt
def magazine_view(request):
    # Default values
    title = ""
    subtitle = ""
    author = ""
    date_text = ""
    bg_color = "#1a1a2e"
    font_color = "#ffffff"
    title_size = "48"
    subtitle_size = "24"
    font_family = "Georgia"
    selected_image = "1"
    
    show_preview = False
    
    if request.method == 'POST':
        title = request.POST.get('title', 'Magazine Title')
        subtitle = request.POST.get('subtitle', '')
        author = request.POST.get('author', '')
        date_text = request.POST.get('date_text', '')
        bg_color = request.POST.get('bg_color', '#1a1a2e')
        font_color = request.POST.get('font_color', '#ffffff')
        title_size = request.POST.get('title_size', '48')
        subtitle_size = request.POST.get('subtitle_size', '24')
        font_family = request.POST.get('font_family', 'Georgia')
        selected_image = request.POST.get('selected_image', '1')
        show_preview = True
    
    # Build HTML page
    html = build_html_page(
        title, subtitle, author, date_text,
        bg_color, font_color, title_size, subtitle_size,
        font_family, selected_image, show_preview
    )
    return HttpResponse(html)


def build_html_page(title, subtitle, author, date_text, bg_color, font_color, 
                    title_size, subtitle_size, font_family, selected_image, show_preview):
    """Build the complete HTML page using Python strings"""
    
    # Image URLs (using placeholder images)
    images = {
        '1': 'https://images.unsplash.com/photo-1506905925346-21bda4d32df4?w=400&h=500&fit=crop',
        '2': 'https://images.unsplash.com/photo-1469474968028-56623f02e42e?w=400&h=500&fit=crop',
        '3': 'https://images.unsplash.com/photo-1447752875215-b2761acb3c5d?w=400&h=500&fit=crop',
        '4': 'https://images.unsplash.com/photo-1433086966358-54859d0ed716?w=400&h=500&fit=crop',
        '5': 'https://images.unsplash.com/photo-1470071459604-3b5ec3a7fe05?w=400&h=500&fit=crop'
    }
    
    selected_image_url = images.get(selected_image, images['1'])
    
    # Font families
    fonts = ['Georgia', 'Arial', 'Times New Roman', 'Verdana', 'Courier New', 'Impact', 'Comic Sans MS']
    
    # Generate font family options
    font_options = ""
    for font in fonts:
        selected = 'selected' if font == font_family else ''
        font_options += f'<option value="{font}" {selected}>{font}</option>'
    
    # Generate image options
    image_options = ""
    for i in range(1, 6):
        selected = 'selected' if str(i) == selected_image else ''
        image_options += f'<option value="{i}" {selected}>Image {i}</option>'
    
    # Font size options for title
    title_size_options = ""
    for size in [32, 36, 40, 44, 48, 52, 56, 60, 64, 72]:
        selected = 'selected' if str(size) == title_size else ''
        title_size_options += f'<option value="{size}" {selected}>{size}px</option>'
    
    # Font size options for subtitle
    subtitle_size_options = ""
    for size in [14, 16, 18, 20, 22, 24, 28, 32]:
        selected = 'selected' if str(size) == subtitle_size else ''
        subtitle_size_options += f'<option value="{size}" {selected}>{size}px</option>'
    
    # Preview section
    preview_html = ""
    if show_preview:
        preview_html = f'''
        <div class="preview-section">
            <h2>Magazine Front Cover Preview</h2>
            <div class="magazine-cover" style="background-color: {bg_color};">
                <div class="cover-image">
                    <img src="{selected_image_url}" alt="Cover Image">
                </div>
                <div class="cover-content">
                    <h1 class="cover-title" style="color: {font_color}; font-size: {title_size}px; font-family: '{font_family}', serif;">
                        {title if title else 'Magazine Title'}
                    </h1>
                    <p class="cover-subtitle" style="color: {font_color}; font-size: {subtitle_size}px; font-family: '{font_family}', serif;">
                        {subtitle}
                    </p>
                    <div class="cover-footer" style="color: {font_color}; font-family: '{font_family}', serif;">
                        <span class="cover-author">{author}</span>
                        <span class="cover-date">{date_text}</span>
                    </div>
                </div>
            </div>
        </div>
        '''
    
    # CSS styles
    styles = '''
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        body {
            font-family: Arial, sans-serif;
            background-color: #f5f5f5;
            min-height: 100vh;
            padding: 20px;
        }
        .container {
            max-width: 1200px;
            margin: 0 auto;
            display: flex;
            flex-wrap: wrap;
            gap: 30px;
        }
        h1.page-title {
            width: 100%;
            text-align: center;
            color: #333;
            margin-bottom: 20px;
            font-size: 28px;
        }
        .form-section {
            flex: 1;
            min-width: 350px;
            background: white;
            padding: 25px;
            border-radius: 10px;
            box-shadow: 0 2px 15px rgba(0,0,0,0.1);
        }
        .form-section h2 {
            color: #333;
            margin-bottom: 20px;
            padding-bottom: 10px;
            border-bottom: 2px solid #e0e0e0;
        }
        .form-group {
            margin-bottom: 18px;
        }
        label {
            display: block;
            margin-bottom: 6px;
            font-weight: bold;
            color: #555;
            font-size: 14px;
        }
        input[type="text"], select, textarea {
            width: 100%;
            padding: 10px;
            border: 2px solid #ddd;
            border-radius: 6px;
            font-size: 14px;
            transition: border-color 0.3s;
        }
        input[type="text"]:focus, select:focus, textarea:focus {
            outline: none;
            border-color: #667eea;
        }
        input[type="color"] {
            width: 100%;
            height: 45px;
            padding: 5px;
            border: 2px solid #ddd;
            border-radius: 6px;
            cursor: pointer;
        }
        .color-group {
            display: flex;
            gap: 15px;
        }
        .color-group > div {
            flex: 1;
        }
        .size-group {
            display: flex;
            gap: 15px;
        }
        .size-group > div {
            flex: 1;
        }
        button {
            width: 100%;
            padding: 14px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            border-radius: 8px;
            font-size: 16px;
            font-weight: bold;
            cursor: pointer;
            transition: transform 0.2s, box-shadow 0.2s;
        }
        button:hover {
            transform: translateY(-2px);
            box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
        }
        .preview-section {
            flex: 1;
            min-width: 350px;
            background: white;
            padding: 25px;
            border-radius: 10px;
            box-shadow: 0 2px 15px rgba(0,0,0,0.1);
        }
        .preview-section h2 {
            color: #333;
            margin-bottom: 20px;
            padding-bottom: 10px;
            border-bottom: 2px solid #e0e0e0;
        }
        .magazine-cover {
            width: 100%;
            aspect-ratio: 8.5/11;
            max-height: 70vh;
            border-radius: 8px;
            overflow: hidden;
            box-shadow: 0 10px 40px rgba(0,0,0,0.3);
            display: flex;
            flex-direction: column;
            position: relative;
        }
        .cover-image {
            height: 55%;
            overflow: hidden;
        }
        .cover-image img {
            width: 100%;
            height: 100%;
            object-fit: cover;
        }
        .cover-content {
            flex: 1;
            padding: 20px;
            display: flex;
            flex-direction: column;
            justify-content: center;
        }
        .cover-title {
            margin-bottom: 10px;
            line-height: 1.2;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
        }
        .cover-subtitle {
            margin-bottom: 15px;
            opacity: 0.9;
            line-height: 1.4;
        }
        .cover-footer {
            margin-top: auto;
            display: flex;
            justify-content: space-between;
            font-size: 14px;
            opacity: 0.8;
        }
        .image-preview {
            display: flex;
            gap: 10px;
            margin-top: 10px;
            flex-wrap: wrap;
        }
        .image-preview img {
            width: 50px;
            height: 60px;
            object-fit: cover;
            border-radius: 4px;
            cursor: pointer;
            border: 2px solid transparent;
            transition: border-color 0.3s;
        }
        .image-preview img:hover {
            border-color: #667eea;
        }
        @media (max-width: 800px) {
            .container {
                flex-direction: column;
            }
            .magazine-cover {
                max-height: 60vh;
            }
        }
    '''
    
    # Build the complete HTML
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Magazine Cover Generator</title>
    <link rel="stylesheet" href="/static/magazine/style.css">
    <style>{styles}</style>
</head>
<body>
    <div class="container">
        <h1 class="page-title">Magazine Front Cover Generator</h1>
        
        <div class="form-section">
            <h2>Design Options</h2>
            
            <form method="POST">
                <div class="form-group">
                    <label for="title">Magazine Title:</label>
                    <input type="text" name="title" id="title" value="{title}" placeholder="Enter magazine title" required>
                </div>
                
                <div class="form-group">
                    <label for="subtitle">Subtitle / Tagline:</label>
                    <input type="text" name="subtitle" id="subtitle" value="{subtitle}" placeholder="Enter subtitle or tagline">
                </div>
                
                <div class="form-group">
                    <label for="author">Author / Editor:</label>
                    <input type="text" name="author" id="author" value="{author}" placeholder="Enter author name">
                </div>
                
                <div class="form-group">
                    <label for="date_text">Date / Issue:</label>
                    <input type="text" name="date_text" id="date_text" value="{date_text}" placeholder="e.g., January 2026">
                </div>
                
                <div class="form-group">
                    <label for="selected_image">Select Cover Image:</label>
                    <select name="selected_image" id="selected_image">
                        {image_options}
                    </select>
                    <div class="image-preview">
                        <img src="{images['1']}" alt="Image 1" title="Image 1">
                        <img src="{images['2']}" alt="Image 2" title="Image 2">
                        <img src="{images['3']}" alt="Image 3" title="Image 3">
                        <img src="{images['4']}" alt="Image 4" title="Image 4">
                        <img src="{images['5']}" alt="Image 5" title="Image 5">
                    </div>
                </div>
                
                <div class="form-group color-group">
                    <div>
                        <label for="bg_color">Background Color:</label>
                        <input type="color" name="bg_color" id="bg_color" value="{bg_color}">
                    </div>
                    <div>
                        <label for="font_color">Font Color:</label>
                        <input type="color" name="font_color" id="font_color" value="{font_color}">
                    </div>
                </div>
                
                <div class="form-group size-group">
                    <div>
                        <label for="title_size">Title Font Size:</label>
                        <select name="title_size" id="title_size">
                            {title_size_options}
                        </select>
                    </div>
                    <div>
                        <label for="subtitle_size">Subtitle Font Size:</label>
                        <select name="subtitle_size" id="subtitle_size">
                            {subtitle_size_options}
                        </select>
                    </div>
                </div>
                
                <div class="form-group">
                    <label for="font_family">Font Family:</label>
                    <select name="font_family" id="font_family">
                        {font_options}
                    </select>
                </div>
                
                <button type="submit">Generate Cover</button>
            </form>
        </div>
        
        {preview_html}
    </div>
</body>
</html>'''
    
    return html
