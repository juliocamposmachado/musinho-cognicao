#!/usr/bin/env python3
"""Executor de cognicao do Musinho — roda no GitHub Actions (ou em qualquer lugar).
Le a fila de perguntas (fila.json), para cada uma: procura na pastinha do assunto;
se nao tem, pesquisa na internet, estrutura em JSON e grava (versao+hash).
Ao final, espelha os registros novos no paste e atualiza o indice.
Peso: este script tem poucos KB; cada registro, poucos KB. O paste nao pesa nada.
"""
import json, hashlib, time, urllib.request, urllib.parse, os, subprocess

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pastinhas")
INDICE_URL = os.environ.get("INDICE_URL", "https://paste.rs/DNNT3")

def hash_de(payload):
    canon = json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(canon.encode()).hexdigest()

def buscar(assunto, chave):
    caminho = os.path.join(BASE, assunto, chave + ".json")
    if os.path.exists(caminho):
        rec = json.load(open(caminho))
        assert hash_de(rec["payload"]) == rec["hash"]
        return rec
    return None

def pesquisar(pergunta):
    q = urllib.parse.quote(pergunta)
    req = urllib.request.Request(
        f"https://pt.wikipedia.org/w/api.php?action=query&list=search&srsearch={q}&srlimit=3&format=json",
        headers={"User-Agent": "MusinhoCognicao/1.0 (radio tatuape fm; contato radiotatuapefm@gmail.com)"})
    dados = None
    for tentativa in range(3):
        try:
            dados = json.loads(urllib.request.urlopen(req, timeout=20).read().decode())
            break
        except Exception as e:
            print(f"[pesquisa] tentativa {tentativa+1} falhou: {e}")
            time.sleep(5 * (tentativa + 1))
    if dados is None:
        return []
    fontes = []
    for item in dados.get("query", {}).get("search", []):
        titulo = item["title"]
        req2 = urllib.request.Request(
            "https://pt.wikipedia.org/api/rest_v1/page/summary/" + urllib.parse.quote(titulo.replace(" ", "_")),
            headers={"User-Agent": "MusinhoCognicao/1.0"})
        try:
            r = json.loads(urllib.request.urlopen(req2, timeout=20).read().decode())
            fontes.append({"titulo": titulo, "trecho": r.get("extract", "")[:300],
                           "url": r.get("content_urls", {}).get("desktop", {}).get("page", "")})
        except Exception:
            pass
    return fontes

def gravar(assunto, chave, payload):
    os.makedirs(os.path.join(BASE, assunto), exist_ok=True)
    caminho = os.path.join(BASE, assunto, chave + ".json")
    versao = json.load(open(caminho))["versao"] + 1 if os.path.exists(caminho) else 1
    rec = {"chave": chave, "versao": versao, "hash": hash_de(payload),
           "criado_em": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "payload": payload}
    json.dump(rec, open(caminho, "w"), ensure_ascii=False, indent=1)
    return rec

def espelhar(rec):
    corpo = json.dumps(rec, ensure_ascii=False).encode()
    req = urllib.request.Request("https://paste.rs/", data=corpo, method="POST",
                                 headers={"User-Agent": "MusinhoCognicao/1.0"})
    return urllib.request.urlopen(req, timeout=20).read().decode().strip()


def atualizar_indice():
    """Indice publico das fichinhas — o site le daqui (uma leitura, sem polling)."""
    indice = {}
    for assunto in sorted(os.listdir(BASE)) if os.path.isdir(BASE) else []:
        pasta = os.path.join(BASE, assunto)
        if not os.path.isdir(pasta):
            continue
        for arq in sorted(os.listdir(pasta)):
            if arq.endswith(".json"):
                rec = json.load(open(os.path.join(pasta, arq)))
                indice[f"{assunto}/{rec['chave']}"] = {
                    "versao": rec["versao"], "hash": rec["hash"],
                    "pergunta": rec["payload"].get("pergunta", ""),
                    "resposta": rec["payload"].get("resposta", "")[:280],
                    "criado_em": rec["criado_em"]}
    caminho = os.path.join(os.path.dirname(BASE), "indice.json")
    json.dump({"atualizado_em": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "fichinhas": indice},
              open(caminho, "w"), ensure_ascii=False, indent=1)
    print(f"[indice] {len(indice)} fichinhas")

def main():
    fila = json.load(open(os.path.join(os.path.dirname(BASE), "fila.json")))
    novos = []
    for item in fila:
        assunto, chave, pergunta = item["assunto"], item["chave"], item["pergunta"]
        rec = buscar(assunto, chave)
        if rec:
            print(f"[memoria] {assunto}/{chave} v{rec['versao']}")
            continue
        try:
            fontes = pesquisar(pergunta)
        except Exception as e:
            print(f"[pesquisa falhou] {assunto}/{chave}: {e} (fica para o proximo ciclo)")
            continue
        if not fontes:
            print(f"[sem fonte] {assunto}/{chave} (fica para o proximo ciclo)")
            continue
        payload = {"pergunta": pergunta, "fontes": fontes,
                   "resposta": fontes[0]["trecho"]}
        rec = gravar(assunto, chave, payload)
        print(f"[aprendeu] {assunto}/{chave} v{rec['versao']}")
        novos.append((assunto, chave, rec))
    for assunto, chave, rec in novos:
        try:
            url = espelhar(rec)
            print(f"[espelho] {assunto}/{chave} -> {url}")
        except Exception as e:
            print(f"[espelho falhou] {assunto}/{chave}: {e} (mae local segura)")
    atualizar_indice()
    print("ciclo de cognicao concluido")

if __name__ == "__main__":
    main()
