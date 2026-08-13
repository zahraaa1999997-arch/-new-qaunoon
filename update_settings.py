import os

with open('core/settings.py', 'r') as f:
    content = f.read()

db_config = """DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': os.environ.get('DB_NAME', 'lawyar_db'),
        'USER': os.environ.get('DB_USER', 'lawyar_user'),
        'PASSWORD': os.environ.get('DB_PASSWORD', 'lawyar_strong_password'),
        'HOST': os.environ.get('DB_HOST', 'db'),
        'PORT': os.environ.get('DB_PORT', '5432'),
    }
}"""

if "DATABASES = {" in content:
    start = content.find("DATABASES = {")
    depth = 0
    end = start
    for i in range(start, len(content)):
        if content[i] == '{': depth += 1
        elif content[i] == '}': 
            depth -= 1
            if depth == 0:
                end = i + 1
                break
    content = content[:start] + db_config + content[end:]

if "import os" not in content:
    content = "import os\n" + content

with open('core/settings.py', 'w') as f:
    f.write(content)

print("Settings updated successfully!")
