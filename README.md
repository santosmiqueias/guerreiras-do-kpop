# Guerreiras do K-Pop: edição da Isabela

Jogo de montar e vestir guerreiras idols do K-pop, feito especialmente para a Isabela.

Estrutura de jogo de moda profissional, inspirada em jogos de estilo como Covet Fashion, Dress Up Stylist,
FashionVerse e K-pop Princess:

- **Abertura e menu** com a guerreira no palco, nível, barra de experiência, moedas e estrelas
- **Estúdio**: cabelo, rosto, roupa, calçado, arma, acessório e cenário, com guarda-roupa em gaveta
- **Desfile**: sorteio de tema (8 temas), monte o look com dicas "★ tema" e desfile na passarela;
  três juradas dão notas de Tema, Cores e Estilo, contra duas rivais que ficam mais fortes a cada nível
- **Loja**: peças Raras, Épicas e Lendárias (como o Vestido de gala e a Passarela) compradas com moedas
- **Missões**: 8 desafios de estilo que dão estrelas, moedas e experiência
- **Prêmio diário** que cresce a cada dia seguido, e bônus ao subir de nível
- **Álbum**: tire fotos dos looks (até 12) e baixe como imagem
- Tutorial na primeira visita, efeitos sonoros, vibração e animações
- A guerreira pisca, dança no ritmo da música e mexe a boca enquanto fala com voz neural em português

Para jogar, sirva a pasta por HTTP (por exemplo, GitHub Pages) e abra o `index.html`.
Aberto direto do disco, o navegador bloqueia os arquivos de voz e o jogo usa a voz do aparelho.

Para mudar ou criar falas: edite `ferramentas/falas.json` e rode
`pip install edge-tts && python ferramentas/gerar_voz.py --tudo`.

## Celular Android

**Instalar o app (APK):** a cada envio para a branch `main`, o GitHub Actions gera o arquivo
`GuerreirasKPop-Isabela.apk` e publica na aba **Releases** do repositório. Baixe o arquivo no celular
Android e toque nele para instalar (o Android pede para permitir "instalar apps desconhecidos").

O app funciona sem internet: o jogo, as fontes e as vozes ficam dentro dele.

**Gerar o APK no computador** (precisa do Android Studio):

```bash
npm install
npm run preparar
npx cap add android
npx capacitor-assets generate --android
npx cap open android
```

Também é um PWA: hospedado com HTTPS (por exemplo, GitHub Pages), o Chrome do Android oferece
"Adicionar à tela inicial" e o jogo abre em tela cheia, mesmo offline.
