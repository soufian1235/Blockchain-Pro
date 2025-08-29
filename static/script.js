document.getElementById('btn-add').addEventListener('click', ajouterTransaction);
document.getElementById('btn-modify').addEventListener('click', modifierTransaction);


async function ajouterTransaction() {
const tx = document.getElementById('tx').value;
if(!tx) { alert('Entrez une transaction'); return; }
const res = await fetch('/ajouter', { method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify({transaction: tx}) });
const data = await res.json();
alert(data.message + '\nBlockchain valide ? ' + data.valide);
afficherBlockchain();
}


async function afficherBlockchain() {
const res = await fetch('/afficher');
const data = await res.json();
const chainDiv = document.getElementById('chain');
chainDiv.innerHTML = '';
data.chaine.forEach(bloc => {
const div = document.createElement('div');
div.className = 'bloc-card' + (data.valide ? '' : ' invalid');
div.innerHTML = `<strong>Index:</strong> ${bloc.index}<br><strong>Données:</strong> ${bloc.donnees}<br><strong>Hash:</strong> ${bloc.hash}<br><strong>Timestamp:</strong> ${new Date(bloc.timestamp*1000).toLocaleString()}`;
chainDiv.appendChild(div);
});
}


async function modifierTransaction() {
const index = document.getElementById('index_mod').value;
const new_tx = document.getElementById('new_tx').value;
if(index === '' || new_tx === '') { alert('Remplissez les champs'); return; }
const res = await fetch('/modifier', { method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify({index: index, donnees: new_tx}) });
const data = await res.json();
alert(data.message + (data.valide !== undefined ? '\nBlockchain valide ? ' + data.valide : ''));
afficherBlockchain();
}
afficherBlockchain();
