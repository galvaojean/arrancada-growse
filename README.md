# Arrancada Growse

Jogo de arrancada em 3D para celular: solo, entre dois aparelhos por convite (`/?sala=CODIGO`) ou em turma de até 6 (`/?turma=CODIGO`).
Site estático, sem etapa de build.

- `index.html`: o jogo
- `net.js`: salas (MQTT para sinalização e WebRTC entre os celulares)
- `assets/car.glb`: modelo base "Car Concept", de Eric Chadwick / Darmstadt Graphics Group, CC BY 4.0, simplificado e sem logos (`tools/` tem os scripts)
- `assets/carros.bin`: carros próprios, desenhados em código (`tools/carros/`: `node bin.mjs` gera o arquivo)
- `assets/pessoas.bin`: modelos e público já esculpidos (gerado por `tools/bake.py`)
- `sw.js`: guarda os arquivos pesados no celular, para abrir rápido da segunda vez em diante

## Jogar em turma

- **Modo TV**: abra o jogo na TV ou no notebook, toque em "Jogar em turma" e em "Esta tela é a TV". Cada celular aponta a câmera para o código, monta o carro e vira volante. A TV divide a tela pelo número de pilotos.
- **Cada um no seu celular**: quem cria a sala manda o convite, e cada um corre na própria tela.
- O primeiro que entra escolhe pista, distância e se os carros têm a mesma força. Os pontos somam de uma corrida para a outra (10, 8, 6, 5, 4 e 3).

## Como trocar as propagandas

Tudo fica em `anuncios.json`. No GitHub, abra o arquivo, toque no lápis, edite e salve. Em cerca de 2 minutos muda no jogo, em todas as pistas.

Cada anúncio tem:

- `nome`: o nome grande da placa
- `frase`: a frase menor
- `fundo` e `texto`: as cores, em código como `#c4161c`
- `imagem`: opcional. Envie um PNG para a pasta `assets` e escreva o caminho, por exemplo `assets/logo.png`

Pode ter quantos anúncios quiser. Eles se revezam nos muros, outdoors, lojas, na faixa da largada, na cena da vitória e no resultado.
