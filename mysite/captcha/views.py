from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt
import random
import string

def generate_captcha():
    """Generate a random 6-character captcha"""
    characters = string.ascii_uppercase + string.digits
    return ''.join(random.choice(characters) for _ in range(6))

@csrf_exempt
def captcha_view(request):
    message = None
    message_class = ""
    is_disabled = False
    
    # Get attempt count from session, default to 0
    attempts = request.session.get('captcha_attempts', 0)
    
    # Check if disabled (more than 3 failed attempts)
    if attempts >= 3:
        is_disabled = True
        message = "TextBox disabled! Too many failed attempts (3+). Click Reset to try again."
        message_class = "error"
    
    # Handle reset
    if request.GET.get('refresh'):
        request.session['captcha_attempts'] = 0
        request.session['captcha_text'] = generate_captcha()
        attempts = 0
        is_disabled = False
        message = None
    
    if request.method == 'POST' and not is_disabled:
        user_input = request.POST.get('user_captcha', '').strip().upper()
        stored_captcha = request.session.get('captcha_text', '')
        
        if user_input == stored_captcha:
            message = "SUCCESS! Captcha matched correctly!"
            message_class = "success"
            request.session['captcha_attempts'] = 0
            attempts = 0
            request.session['captcha_text'] = generate_captcha()
        else:
            attempts += 1
            request.session['captcha_attempts'] = attempts
            
            if attempts >= 3:
                is_disabled = True
                message = "TextBox disabled! Too many failed attempts (3+). Click Reset to try again."
                message_class = "error"
            else:
                remaining = 3 - attempts
                message = f"MISMATCH! Captcha did not match. {remaining} attempt(s) remaining."
                message_class = "warning"
            
            request.session['captcha_text'] = generate_captcha()
    else:
        if 'captcha_text' not in request.session:
            request.session['captcha_text'] = generate_captcha()
    
    captcha_text = request.session.get('captcha_text', generate_captcha())
    
    # Build the HTML response using Python
    html = build_html_page(captcha_text, message, message_class, attempts, is_disabled)
    return HttpResponse(html)


def build_html_page(captcha_text, message, message_class, attempts, is_disabled):
    """Build the complete HTML page using Python strings"""
    
    # CSS styles
    styles = '''
        body {
            font-family: Arial, sans-serif;
            background-color: #f0f2f5;
            margin: 0;
            padding: 20px;
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 100vh;
        }
        .container {
            background: white;
            padding: 40px;
            border-radius: 10px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.1);
            max-width: 450px;
            width: 100%;
        }
        h2 {
            text-align: center;
            color: #333;
            margin-bottom: 30px;
        }
        .captcha-display {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 20px;
            border-radius: 8px;
            text-align: center;
            margin-bottom: 25px;
        }
        .captcha-text {
            font-size: 36px;
            font-weight: bold;
            letter-spacing: 8px;
            color: white;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
            font-family: 'Courier New', monospace;
            text-decoration: line-through;
            text-decoration-color: rgba(255,255,255,0.3);
        }
        .form-group {
            margin-bottom: 20px;
        }
        .form-group label {
            display: block;
            margin-bottom: 8px;
            font-weight: bold;
            color: #555;
        }
        .btn-group {
            display: flex;
            gap: 10px;
        }
        button, .btn {
            flex: 1;
            padding: 12px;
            border: none;
            border-radius: 5px;
            font-size: 16px;
            cursor: pointer;
            text-align: center;
            text-decoration: none;
        }
        .btn-submit {
            background-color: #667eea;
            color: white;
        }
        .btn-submit:hover:not(:disabled) {
            background-color: #5a6fd6;
        }
        .btn-submit:disabled {
            background-color: #aaa;
            cursor: not-allowed;
        }
        .btn-refresh {
            background-color: #6c757d;
            color: white;
            display: inline-block;
        }
        .btn-refresh:hover {
            background-color: #5a6268;
        }
        .message {
            margin-top: 20px;
            padding: 15px;
            border-radius: 5px;
            text-align: center;
            font-weight: bold;
        }
        .success {
            background-color: #d4edda;
            color: #155724;
            border: 1px solid #c3e6cb;
        }
        .warning {
            background-color: #fff3cd;
            color: #856404;
            border: 1px solid #ffeeba;
        }
        .error {
            background-color: #f8d7da;
            color: #721c24;
            border: 1px solid #f5c6cb;
        }
        .attempts-info {
            text-align: center;
            margin-top: 15px;
            color: #666;
            font-size: 14px;
        }
    '''
    
    # Message HTML
    message_html = ""
    if message:
        message_html = f'<div class="message {message_class}">{message}</div>'
    
    # Form field rendering
    disabled_attr = 'disabled' if is_disabled else ''
    submit_disabled = 'disabled' if is_disabled else ''
    
    # Build the complete HTML
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Captcha Verification</title>
    <style>{styles}</style>
</head>
<body>
    <div class="container">
        <h2>Captcha Verification</h2>
        
        <div class="captcha-display">
            <span class="captcha-text">{captcha_text}</span>
        </div>
        
        <form method="POST">
            <div class="form-group">
                <label for="id_user_captcha">Enter the Captcha:</label>
                <input type="text" name="user_captcha" id="id_user_captcha"
                       placeholder="Enter captcha here" autocomplete="off" maxlength="6"
                       style="width: 100%; padding: 12px; border: 2px solid #ddd; border-radius: 5px; 
                              font-size: 18px; letter-spacing: 4px; text-align: center; 
                              text-transform: uppercase; box-sizing: border-box;"
                       {disabled_attr} required>
            </div>
            
            <div class="btn-group">
                <button type="submit" class="btn-submit" {submit_disabled}>Verify Captcha</button>
                <a href="?refresh=1" class="btn btn-refresh">Reset</a>
            </div>
        </form>
        
        {message_html}
        
        <div class="attempts-info">
            Failed Attempts: <strong>{attempts}</strong> / 3
        </div>
    </div>
</body>
</html>'''
    
    return html
