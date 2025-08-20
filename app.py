import os
import subprocess
import pickle
from flask import Flask, request, render_template_string

app = Flask(__name__)

# Lỗ hổng: Hardcoded secrets
SECRET_KEY = 'my-super-secret-key-123'
API_TOKEN = 'sk-1234567890abcdef1234567890abcdef'
DATABASE_URL = 'postgresql://admin:password123@localhost:5432/mydb'

@app.route('/execute')
def execute_command():
    cmd = request.args.get('cmd')
    # Lỗ hổng: Command injection
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    return result.stdout

@app.route('/template')
def template_injection():
    name = request.args.get('name', 'World')
    # Lỗ hổng: Server-side template injection
    template = f'<h1>Hello {name}!</h1>'
    return render_template_string(template)

@app.route('/deserialize')
def unsafe_deserialize():
    data = request.args.get('data')
    # Lỗ hổng: Unsafe deserialization
    obj = pickle.loads(data.encode())
    return str(obj)

@app.route('/file')
def read_file():
    filename = request.args.get('file')
    # Lỗ hổng: Path traversal
    with open(f'/var/www/files/{filename}', 'r') as f:
        return f.read()

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0')
EOF

# Tạo file secrets
cat > secrets.py << EOF
# Database credentials
DB_HOST = 'prod-db.company.com'
DB_USER = 'admin'
DB_PASSWORD = 'SuperSecretPassword123!'

# API Keys

AWS_ACCESS_KEY = 'AKIAIOSFODNN7EXAMPLE'
AWS_SECRET_KEY = 'wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY'

# JWT Secret
JWT_SECRET = 'jwt-super-secret-key-for-production'