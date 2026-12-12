// Copia os arquivos do jogo para a pasta www, que vira o app Android.
const fs = require('fs'), path = require('path');
const raiz = path.join(__dirname, '..'), www = path.join(raiz, 'www');
fs.rmSync(www, { recursive: true, force: true });
fs.mkdirSync(www);
for (const item of ['index.html', 'manifest.webmanifest', 'fontes', 'icones', 'voz']) {
  fs.cpSync(path.join(raiz, item), path.join(www, item), { recursive: true });
}
console.log('Pasta www pronta.');
