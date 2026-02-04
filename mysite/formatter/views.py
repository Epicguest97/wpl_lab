from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt

@csrf_exempt
def formatter_view(request):
    name = ""
    message = ""
    display_text = ""
    is_bold = False
    is_italic = False
    is_underline = False
    text_color = "black"
    show_label = False
    
    if request.method == 'POST':
        action = request.POST.get('action', '')
        
        if action == 'display':
            name = request.POST.get('name', '')
            message = request.POST.get('message', '')
            is_bold = request.POST.get('bold') == 'on'
            is_italic = request.POST.get('italic') == 'on'
            is_underline = request.POST.get('underline') == 'on'
            text_color = request.POST.get('color', 'black')
            
            if name and message:
                display_text = f"{name}: {message}"
                show_label = True
            elif name:
                display_text = name
                show_label = True
            elif message:
                display_text = message
                show_label = True
                
        elif action == 'clear':
            # Reset everything
            name = ""
            message = ""
            display_text = ""
            show_label = False
            
        elif action == 'exit':
            # Redirect to a goodbye page or close
            return HttpResponse(build_exit_page())
    
    html = build_html_page(name, message, display_text, is_bold, is_italic, 
                           is_underline, text_color, show_label)
    return HttpResponse(html)


def build_html_page(name, message, display_text, is_bold, is_italic, 
                    is_underline, text_color, show_label):
    """Build the complete HTML page"""
    
    styles = '''
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        body {
            font-family: Arial, sans-serif;
            background: linear-gradient(135deg, #74ebd5 0%, #ACB6E5 100%);
            min-height: 100vh;
            padding: 20px;
            display: flex;
            justify-content: center;
            align-items: center;
        }
        .container {
            background: white;
            padding: 35px;
            border-radius: 15px;
            box-shadow: 0 10px 40px rgba(0,0,0,0.15);
            max-width: 550px;
            width: 100%;
        }
        h2 {
            text-align: center;
            color: #2c3e50;
            margin-bottom: 25px;
            font-size: 24px;
        }
        .form-group {
            margin-bottom: 20px;
        }
        label {
            display: block;
            margin-bottom: 8px;
            font-weight: bold;
            color: #34495e;
        }
        input[type="text"] {
            width: 100%;
            padding: 12px;
            border: 2px solid #ddd;
            border-radius: 8px;
            font-size: 16px;
            transition: border-color 0.3s;
        }
        input[type="text"]:focus {
            outline: none;
            border-color: #3498db;
        }
        .format-section {
            background: #f8f9fa;
            padding: 20px;
            border-radius: 10px;
            margin-bottom: 20px;
        }
        .format-section h3 {
            color: #2c3e50;
            margin-bottom: 15px;
            font-size: 16px;
        }
        .checkbox-group {
            display: flex;
            gap: 25px;
            flex-wrap: wrap;
            margin-bottom: 15px;
        }
        .checkbox-item {
            display: flex;
            align-items: center;
            gap: 8px;
            cursor: pointer;
        }
        .checkbox-item input {
            width: 18px;
            height: 18px;
            cursor: pointer;
        }
        .checkbox-item span {
            color: #555;
            font-size: 14px;
        }
        .color-section h4 {
            color: #2c3e50;
            margin-bottom: 12px;
            font-size: 14px;
        }
        .radio-group {
            display: flex;
            gap: 15px;
            flex-wrap: wrap;
        }
        .radio-item {
            display: flex;
            align-items: center;
            gap: 6px;
            cursor: pointer;
        }
        .radio-item input {
            cursor: pointer;
        }
        .radio-item span {
            font-size: 14px;
        }
        .color-red { color: red; }
        .color-blue { color: blue; }
        .color-green { color: green; }
        .color-purple { color: purple; }
        .color-orange { color: orange; }
        .color-black { color: black; }
        .btn-group {
            display: flex;
            gap: 10px;
            margin-bottom: 20px;
        }
        button {
            flex: 1;
            padding: 12px 20px;
            border: none;
            border-radius: 8px;
            font-size: 15px;
            font-weight: bold;
            cursor: pointer;
            transition: all 0.3s;
        }
        .btn-display {
            background: #3498db;
            color: white;
        }
        .btn-display:hover {
            background: #2980b9;
        }
        .btn-clear {
            background: #e67e22;
            color: white;
        }
        .btn-clear:hover {
            background: #d35400;
        }
        .btn-exit {
            background: #e74c3c;
            color: white;
        }
        .btn-exit:hover {
            background: #c0392b;
        }
        .output-label {
            background: #ecf0f1;
            padding: 20px;
            border-radius: 10px;
            min-height: 60px;
            display: flex;
            align-items: center;
            justify-content: center;
        }
        .output-text {
            font-size: 20px;
            text-align: center;
            word-break: break-word;
        }
        .no-message {
            color: #95a5a6;
            font-style: italic;
        }
    '''
    
    # Build style for output text
    text_styles = []
    if is_bold:
        text_styles.append("font-weight: bold")
    if is_italic:
        text_styles.append("font-style: italic")
    if is_underline:
        text_styles.append("text-decoration: underline")
    text_styles.append(f"color: {text_color}")
    
    output_style = "; ".join(text_styles)
    
    # Checkbox checked states
    bold_checked = 'checked' if is_bold else ''
    italic_checked = 'checked' if is_italic else ''
    underline_checked = 'checked' if is_underline else ''
    
    # Radio button checked states
    color_checks = {
        'black': 'checked' if text_color == 'black' else '',
        'red': 'checked' if text_color == 'red' else '',
        'blue': 'checked' if text_color == 'blue' else '',
        'green': 'checked' if text_color == 'green' else '',
        'purple': 'checked' if text_color == 'purple' else '',
        'orange': 'checked' if text_color == 'orange' else '',
    }
    
    # If no color selected, default to black
    if not any(color_checks.values()):
        color_checks['black'] = 'checked'
    
    # Output display
    if show_label and display_text:
        output_html = f'<span class="output-text" style="{output_style}">{display_text}</span>'
    else:
        output_html = '<span class="no-message">Your formatted message will appear here</span>'
    
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Text Formatter</title>
    <style>{styles}</style>
</head>
<body>
    <div class="container">
        <h2>Text Formatter Application</h2>
        
        <form method="POST">
            <div class="form-group">
                <label for="name">Enter Your Name:</label>
                <input type="text" name="name" id="name" value="{name}" placeholder="Type your name here">
            </div>
            
            <div class="form-group">
                <label for="message">Enter Your Message:</label>
                <input type="text" name="message" id="message" value="{message}" placeholder="Type your message here">
            </div>
            
            <div class="format-section">
                <h3>Text Formatting Options</h3>
                
                <div class="checkbox-group">
                    <label class="checkbox-item">
                        <input type="checkbox" name="bold" {bold_checked}>
                        <span><b>Bold</b></span>
                    </label>
                    <label class="checkbox-item">
                        <input type="checkbox" name="italic" {italic_checked}>
                        <span><i>Italic</i></span>
                    </label>
                    <label class="checkbox-item">
                        <input type="checkbox" name="underline" {underline_checked}>
                        <span><u>Underline</u></span>
                    </label>
                </div>
                
                <div class="color-section">
                    <h4>Select Text Color:</h4>
                    <div class="radio-group">
                        <label class="radio-item">
                            <input type="radio" name="color" value="black" {color_checks['black']}>
                            <span class="color-black">Black</span>
                        </label>
                        <label class="radio-item">
                            <input type="radio" name="color" value="red" {color_checks['red']}>
                            <span class="color-red">Red</span>
                        </label>
                        <label class="radio-item">
                            <input type="radio" name="color" value="blue" {color_checks['blue']}>
                            <span class="color-blue">Blue</span>
                        </label>
                        <label class="radio-item">
                            <input type="radio" name="color" value="green" {color_checks['green']}>
                            <span class="color-green">Green</span>
                        </label>
                        <label class="radio-item">
                            <input type="radio" name="color" value="purple" {color_checks['purple']}>
                            <span class="color-purple">Purple</span>
                        </label>
                        <label class="radio-item">
                            <input type="radio" name="color" value="orange" {color_checks['orange']}>
                            <span class="color-orange">Orange</span>
                        </label>
                    </div>
                </div>
            </div>
            
            <div class="btn-group">
                <button type="submit" name="action" value="display" class="btn-display">
                    Display Message
                </button>
                <button type="submit" name="action" value="clear" class="btn-clear">
                    Clear
                </button>
                <button type="submit" name="action" value="exit" class="btn-exit">
                    Exit
                </button>
            </div>
        </form>
        
        <div class="output-label">
            {output_html}
        </div>
    </div>
</body>
</html>'''
    
    return html


def build_exit_page():
    """Build the exit/goodbye page"""
    
    styles = '''
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        body {
            font-family: Arial, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
        }
        .exit-container {
            background: white;
            padding: 50px;
            border-radius: 15px;
            box-shadow: 0 10px 40px rgba(0,0,0,0.2);
            text-align: center;
        }
        h1 {
            color: #2c3e50;
            margin-bottom: 15px;
        }
        p {
            color: #7f8c8d;
            margin-bottom: 25px;
        }
        .back-btn {
            display: inline-block;
            padding: 12px 30px;
            background: #3498db;
            color: white;
            text-decoration: none;
            border-radius: 25px;
            font-weight: bold;
            transition: background 0.3s;
        }
        .back-btn:hover {
            background: #2980b9;
        }
    '''
    
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Goodbye!</title>
    <style>{styles}</style>
</head>
<body>
    <div class="exit-container">
        <h1>Goodbye! 👋</h1>
        <p>Thank you for using the Text Formatter Application.</p>
        <a href="/formatter/" class="back-btn">← Go Back</a>
    </div>
</body>
</html>'''
    
    return html
