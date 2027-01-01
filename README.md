# Arrancada Growse

Jogo de arrancada em 3D para celular: solo, entre dois aparelhos por convite (`/?sala=CODIGO`) ou em turma de até 6 (`/?turma=CODIGO`).
Site estático, sem etapa de build.

- `index.html`: o jogo
- `net.js`: salas (MQTT para sinalização e WebRTC entre os celulares)
- `assets/car.glb`: modelo base "Car Concept", de Eric Chadwick / Darmstadt Graphics Group, CC BY 4.0, simplificado e sem logos (`tools/` tem os scripts)
- `assets/`: arquivos pesados com um código no nome, que muda quando o conteúdo muda (assim ninguém recebe versão velha). `carros` são os carros de corrida, `crimson` é a versão completa do Growse Crimson, `garagem` e `gar_*` são a garagem com a luz já calculada, `pessoas` são as pessoas
- `tools/crimson/`: fontes do Growse Crimson e da garagem. `node bin.mjs` gera o carro; `garagem.py`, `assa.py`, `limpa.py` e `expo.py` montam a garagem no Blender (`pip install bpy`), calculam a luz e gravam os arquivos
- `teste.html`: abre uma TV e seis celulares de mentira e mostra se a conexão funciona naquele aparelho
- `tools/carros/`: demais carros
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
- `tools/carros/piloto.mjs`: corpo do piloto do pódio. `node piloto.mjs faz` refaz a malha dentro de `pessoas.bin`
- A placa marca 402, 804 e 1.050 m, e o percurso real é 1,6 vez maior (`ESTI` em `tools/d7.py`)
