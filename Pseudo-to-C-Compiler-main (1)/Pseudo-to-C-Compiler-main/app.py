import subprocess
from flask import Flask, request, jsonify
from flask_cors import CORS
import os

app = Flask(__name__)
CORS(app)

@app.route('/convert', methods=['POST'])
def convert_code():
    data = request.json
    pseudo_code = data['code']

    compiler_path = r"C:\Users\Madhav\OneDrive\Desktop\c con\Pseudo-to-C-Compiler-main (1)\Pseudo-to-C-Compiler-main\pseudo_compiler.exe"

    if not os.path.exists(compiler_path):
        return jsonify({'error': True, 'message': 'Compiler exe not found at ' + compiler_path}), 500

    result = subprocess.run(
        [compiler_path],
        input=pseudo_code,
        capture_output=True,
        text=True
    )

    if result.returncode != 0:
        return jsonify({'error': True, 'message': result.stderr}), 400
    return jsonify({'error': False, 'cCode': result.stdout})

if __name__ == '__main__':
    app.run(debug=True)
