from flask import Flask, request, jsonify
from flask_cors import CORS
import sys
import io

app = Flask(__name__)
# CORS permite que tu celular se conecte al servidor sin bloqueos de seguridad
CORS(app) 

@app.route('/run', methods=['POST'])
def run_code():
    data = request.get_json()
    codigo_python = data.get('code', '')
    
    # Redirigimos temporalmente los 'print' a la memoria
    output_capturado = io.StringIO()
    sys.stdout = output_capturado
    sys.stderr = output_capturado
    
    try:
        # Ejecución real del código enviado
        exec(codigo_python, {})
        resultado = output_capturado.getvalue()
    except Exception as e:
        resultado = f"Error en tu código Python:\n{str(e)}"
    finally:
        # Devolvemos el control a la consola normal de la PC
        sys.stdout = sys.__stdout__
        sys.stderr = sys.__stderr__
        
    return jsonify({'output': resultado})

if __name__ == '__main__':
    # '0.0.0.0' permite que cualquier dispositivo de tu Wi-Fi (como tu celular) se conecte
    app.run(host='0.0.0.0', port=5000, debug=True)