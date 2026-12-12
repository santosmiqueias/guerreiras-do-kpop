# Guerreiras do K-Pop: edição da Isabela

Jogo de montar e vestir guerreiras idols do K-pop, feito especialmente para a Isabela.

- Escolha cabelo, rosto, roupa, calçado, arma, acessório e cenário
- A guerreira pisca, dança no ritmo da música e mexe a boca enquanto fala
- Voz neural em português (falas gravadas na pasta `voz/`), com balões de fala
- 8 desafios de estilo que dão estrelas
- Música animada criada no próprio navegador
- Salve até 8 guerreiras na sua equipe

Para jogar, sirva a pasta por HTTP (por exemplo, GitHub Pages) e abra o `index.html`.
Aberto direto do disco, o navegador bloqueia os arquivos de voz e o jogo usa a voz do aparelho.

Para mudar ou criar falas: edite `ferramentas/falas.json` e rode
`pip install edge-tts && python ferramentas/gerar_voz.py --tudo`.
