#!/bin/bash
# Laço Musinho: sobe perguntas novas do chat (VM) para o banco online
# e traz o índice atualizado. Roda a cada 30 min (cron do Muse).
# fila.json e uma LISTA de {assunto, chave, pergunta} — formato que o
# cognicao.py le. Nao converter para dict.
set -e
cd ~/workspace/musinho-cognicao-actions
# Traz primeiro o que o Actions aprendeu, para o push nao ser rejeitado.
git pull --rebase -q origin main
FILA_VM=$(~/workspace/vm-estudio/vmssh-lan.sh 'cat ~/ia-local-radio/pastinhas-chat/fila-aprendizado.jsonl 2>/dev/null; rm -f ~/ia-local-radio/pastinhas-chat/fila-aprendizado.jsonl' 2>/dev/null || true)
if [ -n "$FILA_VM" ]; then
  echo "$FILA_VM" | python3 -c "
import json,sys,re,unicodedata
def norm(s):
    s=unicodedata.normalize('NFKD',s.lower())
    s=''.join(c for c in s if not unicodedata.combining(c))
    s=re.sub(r'[^a-z0-9 ]',' ',s)
    s=re.sub(r'\s+',' ',s).strip()
    return re.sub(r'^musinho ','',s)
def slug(s):
    s=re.sub(r'^(qual e|o que e|quem e|onde fica|como funciona|me fala sobre) ','',norm(s))
    return '-'.join(s.split()[:6]) or 'pergunta'
try:
    bruto=json.load(open('fila.json'))
    fila=bruto['perguntas'] if isinstance(bruto, dict) else bruto
except Exception: fila=[]
existentes={norm(p.get('pergunta','')) for p in fila}
chaves={(p.get('assunto'),p.get('chave')) for p in fila}
novas=0
for linha in sys.stdin:
    linha=linha.strip()
    if not linha: continue
    try: item=json.loads(linha)
    except Exception: continue
    q=item.get('pergunta','').strip()
    if not q or norm(q) in existentes: continue
    assunto=item.get('assunto','chat-ouvintes')
    chave=item.get('chave') or slug(q)
    if (assunto,chave) in chaves: continue
    fila.append({'assunto':assunto,'chave':chave,'pergunta':q})
    existentes.add(norm(q)); chaves.add((assunto,chave)); novas+=1
json.dump(fila, open('fila.json','w'), ensure_ascii=False, indent=1)
print('fila atualizada:', len(fila), 'novas:', novas)
"
  git add fila.json
  if git diff --cached --quiet; then
    echo "sem perguntas novas de verdade (so duplicadas)"
  else
    git commit -q -m "Laco: perguntas novas do chat para o Musinho aprender"
    git push -q || { git pull --rebase -q origin main && git push -q; }
    echo "subiu para o banco online"
  fi
else
  echo "sem perguntas novas"
fi
