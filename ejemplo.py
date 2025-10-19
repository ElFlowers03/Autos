from flask import Flask, jsonify, render_template_string
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# Catálogo de autos (base de datos simulada)
catalogo_autos = [
    {
        "id": 1,
        "marca": "Toyota",
        "modelo": "Corolla",
        "anio": 2023,
        "precio": 385000,
        "color": "Blanco"
    },
    {
        "id": 2,
        "marca": "Honda",
        "modelo": "Civic",
        "anio": 2024,
        "precio": 425000,
        "color": "Negro"
    },
    {
        "id": 3,
        "marca": "Nissan",
        "modelo": "Versa",
        "anio": 2023,
        "precio": 295000,
        "color": "Gris"
    },
    {
        "id": 4,
        "marca": "Mazda",
        "modelo": "3",
        "anio": 2024,
        "precio": 445000,
        "color": "Rojo"
    },
    {
        "id": 5,
        "marca": "Volkswagen",
        "modelo": "Jetta",
        "anio": 2023,
        "precio": 415000,
        "color": "Azul"
    }
]

HTML_TEMPLATE = '''
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Catálogo de Autos - Microservicio</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }

        .container {
            max-width: 1200px;
            margin: 0 auto;
        }

        h1 {
            color: white;
            text-align: center;
            margin-bottom: 30px;
            font-size: 2.5em;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
        }

        .api-info {
            background: white;
            padding: 20px;
            border-radius: 10px;
            margin-bottom: 30px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        }

        .api-info h2 {
            color: #667eea;
            margin-bottom: 10px;
        }

        .api-info code {
            background: #f4f4f4;
            padding: 5px 10px;
            border-radius: 5px;
            display: inline-block;
            margin: 5px 0;
        }

        .catalog-grid {
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
            gap: 20px;
            margin-top: 20px;
        }

        .car-card {
            background: white;
            border-radius: 15px;
            padding: 25px;
            box-shadow: 0 8px 16px rgba(0,0,0,0.2);
            transition: transform 0.3s, box-shadow 0.3s;
        }

        .car-card:hover {
            transform: translateY(-5px);
            box-shadow: 0 12px 24px rgba(0,0,0,0.3);
        }

        .car-marca {
            font-size: 1.8em;
            font-weight: bold;
            color: #667eea;
            margin-bottom: 5px;
        }

        .car-modelo {
            font-size: 1.3em;
            color: #555;
            margin-bottom: 15px;
        }

        .car-details {
            margin-top: 15px;
        }

        .car-detail {
            display: flex;
            justify-content: space-between;
            padding: 8px 0;
            border-bottom: 1px solid #eee;
        }

        .car-detail:last-child {
            border-bottom: none;
        }

        .detail-label {
            font-weight: 600;
            color: #666;
        }

        .detail-value {
            color: #333;
        }

        .car-precio {
            font-size: 1.5em;
            font-weight: bold;
            color: #27ae60;
            text-align: center;
            margin-top: 15px;
            padding-top: 15px;
            border-top: 2px solid #eee;
        }

        .color-badge {
            display: inline-block;
            width: 20px;
            height: 20px;
            border-radius: 50%;
            vertical-align: middle;
            margin-left: 5px;
            border: 2px solid #ddd;
        }

        .loading {
            text-align: center;
            color: white;
            font-size: 1.5em;
            padding: 40px;
        }

        .error {
            background: #e74c3c;
            color: white;
            padding: 20px;
            border-radius: 10px;
            text-align: center;
            margin: 20px 0;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>🚗 Catálogo de Autos - Microservicio</h1>
        
        <div class="api-info">
            <h2>📡 Endpoints del API</h2>
            <p><strong>GET</strong> <code>/api/autos</code> - Obtener todos los autos</p>
            <p><strong>GET</strong> <code>/api/autos/&lt;id&gt;</code> - Obtener un auto específico</p>
        </div>

        <div id="catalog" class="loading">Cargando catálogo...</div>
    </div>

    <script>
        const colores = {
            'Blanco': '#ffffff',
            'Negro': '#000000',
            'Gris': '#808080',
            'Rojo': '#e74c3c',
            'Azul': '#3498db',
            'Verde': '#27ae60',
            'Amarillo': '#f1c40f'
        };

        async function cargarCatalogo() {
            try {
                const response = await fetch('/api/autos');
                const autos = await response.json();
                
                const catalogDiv = document.getElementById('catalog');
                catalogDiv.className = 'catalog-grid';
                catalogDiv.innerHTML = '';

                autos.forEach(auto => {
                    const card = document.createElement('div');
                    card.className = 'car-card';
                    
                    const colorHex = colores[auto.color] || '#cccccc';
                    
                    card.innerHTML = `
                        <div class="car-marca">${auto.marca}</div>
                        <div class="car-modelo">${auto.modelo}</div>
                        <div class="car-details">
                            <div class="car-detail">
                                <span class="detail-label">Año:</span>
                                <span class="detail-value">${auto.anio}</span>
                            </div>
                            <div class="car-detail">
                                <span class="detail-label">Color:</span>
                                <span class="detail-value">
                                    ${auto.color}
                                    <span class="color-badge" style="background-color: ${colorHex}"></span>
                                </span>
                            </div>
                        </div>
                        <div class="car-precio">$${auto.precio.toLocaleString('es-MX')} MXN</div>
                    `;
                    
                    catalogDiv.appendChild(card);
                });
            } catch (error) {
                document.getElementById('catalog').innerHTML = 
                    '<div class="error">Error al cargar el catálogo: ' + error.message + '</div>';
            }
        }

        cargarCatalogo();
    </script>
</body>
</html>
'''

# Ruta principal - Interfaz web
@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

# Endpoint API - Obtener todos los autos
@app.route('/api/autos', methods=['GET'])
def obtener_autos():
    return jsonify(catalogo_autos), 200

# Endpoint API - Obtener un auto por ID
@app.route('/api/autos/<int:auto_id>', methods=['GET'])
def obtener_auto(auto_id):
    auto = next((a for a in catalogo_autos if a['id'] == auto_id), None)
    if auto:
        return jsonify(auto), 200
    else:
        return jsonify({"error": "Auto no encontrado"}), 404

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)