# Cadeia de sinal — do estúdio ao ouvido

Caminho do som da Rádio Tatuapé FM:
biblioteca → Mixxx (VM estudio-dj-muse) → relay → Icecast próprio
→ túnel (Funnel) → site/Alexa/diretórios → aparelho do ouvinte
→ amplificador/caixa/fone → sala → ouvido.

Onde o som pode quebrar (e como se percebe):
- Silêncio com stream "online": buffer cheio de nada. Online não
  prova som — medir nível (RMS/máximo) prova.
- Bitrate baixo: 128 kbps/44,1 kHz é o padrão; abaixo, o agudo
  vira "água" (artefato de codec).
- Dupla equalização: preset do site + EQ do aparelho + curva de
  estúdio somando sem teto → distorção. Limitador segura.
- Bluetooth: codec e latência variam; parear em aparelho novo =
  ambiente novo (a Equalização Ativa detecta e oferece calibrar).
- Volume: ganho demais num estágio só distorce; distribuir.

Cercas da casa: Mixxx nunca direto no DNAS; nunca reiniciar o
relay transmitindo; nunca fechar o Mixxx por automação; Alexa
fora do ar = rádio fora do ar; transmissão primeiro, sempre.
Engenharia nova entra como camada que soma, nunca quebra o que
funciona; backup antes, prova depois, caminho de volta pronto.
