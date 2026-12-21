# Emissão × recepção — a função de transferência

Todo sistema de som modifica o sinal. Para saber quanto, mede-se
em dois pontos:

- EMISSÃO: o espectro que enviamos. No site, um analisador
  (AnalyserNode) lê eletricamente o stream em tempo real: nível
  por frequência, RMS (energia média), picos em dBFS.
- RECEPÇÃO: o espectro que volta do ambiente, captado pelo
  microfone do aparelho do ouvinte (só com consentimento, ~8 s,
  nada gravado nem enviado).
- DIFERENÇA por banda = o que aparelho + sala modificaram.
  Grave enviado cheio e recebido fraco: o ambiente "comeu" grave.
  Frequência que volta mais forte: ressonância do ambiente.

Isso se chama função de transferência do sistema. A música é o
sinal de teste. A correção da Equalização Ativa é o inverso da
diferença, limitado a ±6 dB por banda para nunca exagerar.

Limites honestos: o navegador não mede watts (sem sensor de
consumo). Nível de saída (RMS × volume) é procuração, não watts.
Microfone de celular não é instrumento calibrado: mede diferenças
relativas bem, valores absolutos mal. Por isso corrigimos a
diferença, nunca perseguimos um número absoluto.
