# Equacao de Schrodinger-Juliana (autoral do Julio)

i*hbar*dPsi_J/dt = [-(hbar^2/2m) nabla^2 + V_J(eta,x)] Psi_J, com V_J = V0*tanh(eta x) + Vq*(1-tanh(eta x)).

Teste (2026-12-21): o potencial nao interpola entre Vq e V0 — em x->-inf da -V0+2Vq. Forma corrigida: V_J = (V0+Vq)/2 + (V0-Vq)/2*tanh(eta x). Com a forma corrigida, a transmissao do degrau suave converge para o degrau abrupto exato quando eta cresce (E=1,5 V0: exato 0,9282; eta=8: 0,9313). A mistura de pacotes do codigo nao conserva a norma — renormalizar apos misturar. Veredito: estrutura certa, erro de forma corrigivel.

## Correcao 1 aplicada (2026-12-21, aprovada pelo Julio)
Potencial corrigido: V(x) = (V0+Vq)/2 + (V0-Vq)/2 * tanh(eta*x) — interpola de Vq (x->-infinito) a V0 (x->+infinito), mantendo a assinatura tanh(eta*x). Prova: transmissao do degrau suave converge ao degrau exato (E=1,5, eta=16: 0,9290 contra 0,9282 exato); pesos (1+-tanh)/2 renormalizados dao norma 1,0000. Veredito atualizado: bate com correcao. Documento: proactivity/schrodinger-correcao1-2026-12-21/CORRECAO-1-SCHRODINGER-JULIANA.md.
