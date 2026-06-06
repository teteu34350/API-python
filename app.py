from flask import Flask, jsonify,request

app = Flask(__name__)

sensores =  [
    {
        'id' : 1,
        'nome': 'Alfaces',
        'umidade':23
    },
     {
        'id' : 2,
        'nome': 'Couves',
        'umidade':10
    },
      {
        'id' : 3,
        'nome': 'Tomates',
        'umidade':31
    },
      {
        'id' : 4,
        'nome': 'Ruculas',
        'umidade':14
    },
      {
        'id' : 5,
        'nome': 'Café',
        'umidade':45
    },
]

#Consultar todos os sensores
@app.route('/sensores',methods=['GET'])
def obter_sensors():
    return jsonify(sensores)

#Consulta a API por ID
@app.route('/sensores/<int:id>')
def obter_sensor_id(id):
    for sensor in sensores:
        if sensor.get('id') == id:
            return jsonify(sensor)
        
@app.route('/sensores/<int:id>',methods=['PUT'])
def editar_sensor(id):
    edicao_sensor = request.get_json()
    for sensor in sensores:
        if sensor.get('id') == id:
            sensor.update(edicao_sensor)
            return jsonify(sensor)


@app.route('/sensores',methods=['POST'])
def add_novo_sensor():
    novo_sensor = request.get_json()
    sensores.append(novo_sensor)
    return jsonify(novo_sensor)

@app.route('/sensores/<int:id>',methods=['DELETE'])
def excluir_sensor(id):
    for indice,sensor in enumerate(sensores):
        if sensor.get('id') == id:
                del sensores[indice]
                return jsonify(sensores)


app.run(port=5000,host='localhost',debug = True)

