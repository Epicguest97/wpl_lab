from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt

@csrf_exempt
def calculate_view(request):
    result = None
    num1 = ""
    num2 = ""
    operation = ""
    error = None
    
    if request.method == 'POST':
        num1 = request.POST.get('num1', '')
        num2 = request.POST.get('num2', '')
        operation = request.POST.get('operation', '')
        
        try:
            n1 = int(num1)
            n2 = int(num2)
            
            if operation == 'add':
                result = n1 + n2
            elif operation == 'subtract':
                result = n1 - n2
            elif operation == 'multiply':
                result = n1 * n2
            elif operation == 'divide':
                if n2 == 0:
                    error = "Cannot divide by zero!"
                else:
                    result = n1 / n2
            else:
                error = "Please select an operation"
        except ValueError:
            error = "Please enter valid integers"
    
    # Build HTML page using Python
    html = build_html_page(num1, num2, operation, result, error)
    return HttpResponse(html)


def build_html_page(num1, num2, operation, result, error):
    """Build the complete HTML page using Python strings"""
    
    # CSS styles
    styles = '''
        body {
            font-family: Arial, sans-serif;
            background-color: #e8f4f8;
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
            border-radius: 15px;
            box-shadow: 0 4px 20px rgba(0,0,0,0.1);
            max-width: 400px;
            width: 100%;
        }
        h2 {
            text-align: center;
            color: #2c3e50;
            margin-bottom: 30px;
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
        input[type="number"], select {
            width: 100%;
            padding: 12px;
            border: 2px solid #bdc3c7;
            border-radius: 8px;
            font-size: 16px;
            box-sizing: border-box;
            transition: border-color 0.3s;
        }
        input[type="number"]:focus, select:focus {
            outline: none;
            border-color: #3498db;
        }
        button {
            width: 100%;
            padding: 14px;
            background-color: #3498db;
            color: white;
            border: none;
            border-radius: 8px;
            font-size: 18px;
            font-weight: bold;
            cursor: pointer;
            transition: background-color 0.3s;
        }
        button:hover {
            background-color: #2980b9;
        }
        .result-box {
            margin-top: 25px;
            padding: 20px;
            border-radius: 8px;
            text-align: center;
            font-size: 20px;
            font-weight: bold;
        }
        .success {
            background-color: #d5f4e6;
            color: #27ae60;
            border: 2px solid #27ae60;
        }
        .error {
            background-color: #fadbd8;
            color: #e74c3c;
            border: 2px solid #e74c3c;
        }
        .operation-symbol {
            font-size: 24px;
            color: #3498db;
        }
    '''
    
    # Generate options for dropdown with selected state
    operations = [
        ('', '-- Select Operation --'),
        ('add', 'Addition (+)'),
        ('subtract', 'Subtraction (-)'),
        ('multiply', 'Multiplication (×)'),
        ('divide', 'Division (÷)')
    ]
    
    options_html = ""
    for value, label in operations:
        selected = 'selected' if value == operation else ''
        options_html += f'<option value="{value}" {selected}>{label}</option>'
    
    # Result or error display
    result_html = ""
    if error:
        result_html = f'<div class="result-box error">{error}</div>'
    elif result is not None:
        # Get operation symbol
        symbols = {'add': '+', 'subtract': '-', 'multiply': '×', 'divide': '÷'}
        symbol = symbols.get(operation, '')
        result_html = f'''
        <div class="result-box success">
            {num1} <span class="operation-symbol">{symbol}</span> {num2} = {result}
        </div>
        '''
    
    # Build the complete HTML
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Calculator</title>
    <style>{styles}</style>
</head>
<body>
    <div class="container">
        <h2>Basic Arithmetic Calculator</h2>
        
        <form method="POST">
            <div class="form-group">
                <label for="num1">First Number:</label>
                <input type="number" name="num1" id="num1" value="{num1}" placeholder="Enter first integer" required>
            </div>
            
            <div class="form-group">
                <label for="num2">Second Number:</label>
                <input type="number" name="num2" id="num2" value="{num2}" placeholder="Enter second integer" required>
            </div>
            
            <div class="form-group">
                <label for="operation">Select Operation:</label>
                <select name="operation" id="operation" required>
                    {options_html}
                </select>
            </div>
            
            <button type="submit">Calculate</button>
        </form>
        
        {result_html}
    </div>
</body>
</html>'''
    
    return html
