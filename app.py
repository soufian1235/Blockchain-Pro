from flask import Flask, request, jsonify, render_template
from blockchain import Blockchain, signer_transaction

app = Flask(__name__, template_folder='templates', static_folder='static')
blockchain = Blockchain()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/ajouter', methods=['POST'])
def ajouter():
    data = request.get_json()
    tx = data.get('transaction', '')
    if not tx:
        return jsonify({'message': 'Transaction vide'}), 400
    signature = signer_transaction(tx)
    donnees_finales = f"{tx} | Signature: {signature[:20]}..."
    bloc = blockchain.ajouter_bloc(donnees_finales)
    return jsonify({'message': 'Bloc ajouté', 'bloc': bloc, 'valide': blockchain.chaine_valide()})

@app.route('/afficher', methods=['GET'])
def afficher():
    return jsonify({'chaine': [b.to_dict() for b in blockchain.chaine], 'valide': blockchain.chaine_valide()})

@app.route('/modifier', methods=['POST'])
def modifier():
    data = request.get_json()
    index = int(data.get('index', -1))
    nouvelle_donnee = data.get('donnees', '')
    indices_modifiables = [b.index for b in blockchain.chaine if b.index != 0]
    if index in indices_modifiables:
        blockchain.chaine[index].donnees = nouvelle_donnee
        blockchain.recalculer_hash_suivants(index)
        return jsonify({'message': 'Transaction modifiée', 'valide': blockchain.chaine_valide()})
    return jsonify({'message': 'Index invalide'}), 400

if __name__ == '__main__':
    app.run(debug=True)
