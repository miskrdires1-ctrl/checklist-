with open(r'C:\Users\miskr\.gemini\antigravity\scratch\silabs-tech-checklist\build_60_30_10.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace ${i} with ${{i}} and ${idx} with ${{idx}}
content = content.replace('${i}', '${{i}}').replace('${idx}', '${{idx}}')

with open(r'C:\Users\miskr\.gemini\antigravity\scratch\silabs-tech-checklist\build_60_30_10.py', 'w', encoding='utf-8') as f:
    f.write(content)

print('Escaped braces successfully')
