# Gera arte/lista.json: a lista de todos os arquivos da pasta arte.
# O jogo lê esta lista para achar pilotos, animações, motos, céus etc.
# sem depender da API do GitHub (que só deixa 60 consultas por hora).
import json, os
out = {}
for root, dirs, files in os.walk('arte'):
    dirs.sort()
    d = root.replace(os.sep, '/')
    items = [{'name': n, 'type': 'dir'} for n in dirs]
    items += [{'name': n, 'type': 'file', 'size': os.path.getsize(os.path.join(root, n))} for n in sorted(files) if n != 'lista.json']
    out[d] = items
with open('arte/lista.json', 'w', encoding='utf-8') as f:
    json.dump(out, f, ensure_ascii=False, separators=(',', ':'))
print(len(out), 'pastas')
