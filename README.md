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
