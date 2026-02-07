"""
Convert Executive Summary to PDF-ready HTML
Open the HTML file in your browser and use Print > Save as PDF
"""
import os
import re

# Read markdown file
with open('Executive_Summary.md', 'r', encoding='utf-8') as f:
    content = f.read()

# Convert markdown to HTML
lines = content.split('\n')
html_lines = []

for line in lines:
    if line.startswith('# '):
        html_lines.append(f'<h1>{line[2:]}</h1>')
    elif line.startswith('## '):
        html_lines.append(f'<h2>{line[3:]}</h2>')
    elif line.startswith('**') and line.endswith('**'):
        html_lines.append(f'<p><strong>{line[2:-2]}</strong></p>')
    elif line.startswith('- '):
        html_lines.append(f'<p>• {line[2:]}</p>')
    elif line.strip() == '':
        html_lines.append('<br>')
    else:
        # Replace ** with <strong> tags
        line = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', line)
        html_lines.append(f'<p>{line}</p>')

body_content = '\n'.join(html_lines)

# Create styled HTML
html = '''<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>Executive Summary - Inventory Optimization</title>
    <style>
        @media print {
            body { margin: 1in; }
        }
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            line-height: 1.6;
            max-width: 850px;
            margin: 40px auto;
            padding: 20px;
            color: #333;
        }
        h1 {
            color: #2c3e50;
            border-bottom: 3px solid #3498db;
            padding-bottom: 10px;
            page-break-after: avoid;
        }
        h2 {
            color: #34495e;
            margin-top: 25px;
            border-bottom: 2px solid #ecf0f1;
            padding-bottom: 8px;
            page-break-after: avoid;
        }
        p {
            margin-bottom: 12px;
            text-align: justify;
            page-break-inside: avoid;
        }
        strong {
            color: #2980b9;
        }
    </style>
</head>
<body>
''' + body_content + '''
</body>
</html>'''

# Save HTML
output_file = 'Executive_Summary.html'
with open(output_file, 'w', encoding='utf-8') as f:
    f.write(html)

print(f"✓ HTML file created: {output_file}")
print(f"✓ Location: {os.path.abspath(output_file)}")
print("\nTo create PDF:")
print("1. Open Executive_Summary.html in your browser")
print("2. Press Ctrl+P (or File > Print)")
print("3. Select 'Save as PDF' or 'Microsoft Print to PDF'")
print("4. Click Save")
