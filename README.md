# Musinho — Cognição Portátil

O cérebro executor do DJ Musinho (Rádio Tatuapé FM, criada por Julio Cesar Campos Machado),
reconstruído para expandir sem depender de uma máquina só.

- `cognicao.py` — o executor: procura na pastinha do assunto; se não tem, pesquisa na
  internet, estrutura em JSON e grava (versão + hash). Depois espelha no paste.
- `pastinhas/` — os bancos por assunto (música, rádio, ouvintes...). Texto puro, KBs.
- `fila.json` — perguntas esperando cognição.
- `.github/workflows/cognicao.yml` — o GitHub Actions acorda o executor a cada
  30 minutos (e na mão, quando chamado), roda o ciclo e guarda o que aprendeu.

Arquitetura de Julio Cesar Campos Machado: o script é o cérebro que executa,
as pastinhas são o resto. O paste não pesa nada.
