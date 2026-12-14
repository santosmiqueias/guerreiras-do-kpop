"""Gera as falas da guerreira em MP3 (voz neural pt-BR) a partir de falas.json.
Uso: pip install edge-tts && python ferramentas/gerar_voz.py"""
import asyncio, json, os, sys
try:
    import certifi
    if os.environ.get('CA_BUNDLE'): certifi.where = lambda: os.environ['CA_BUNDLE']
except ImportError: pass
import edge_tts
AQUI = os.path.dirname(os.path.abspath(__file__))
SAIDA = os.path.join(AQUI, '..', 'voz')
VOZ = 'pt-BR-ThalitaMultilingualNeural'
ANIMADA = {'greet','power','combo','done','all','rand','save','r1','nivel','premio','desfile','foto','compra','volta'}
async def main():
    falas = json.load(open(os.path.join(AQUI, 'falas.json'), encoding='utf-8'))
    os.makedirs(SAIDA, exist_ok=True)
    for k, lista in falas.items():
        rate, pitch = ('+14%', '+20Hz') if k in ANIMADA else ('+8%', '+14Hz')
        for i, txt in enumerate(lista):
            arq = os.path.join(SAIDA, f'{k}-{i}.mp3')
            if os.path.exists(arq) and '--tudo' not in sys.argv: continue
            for t in range(3):
                try:
                    await edge_tts.Communicate(txt, VOZ, rate=rate, pitch=pitch).save(arq); break
                except Exception as e:
                    print('erro', k, i, e); await asyncio.sleep(2)
            print('ok', k, i)
asyncio.run(main())
