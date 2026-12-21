# Entropia Juliana (autoral do Julio)

S_J = -k_B * integral rho_J ln(rho_J) dx (entropia de Gibbs/von Neumann padrao — correta). Campo entropico Phi_S = tanh(eta x)(S+I)/2 + sin(eta pi x) e^-alpha x.

Teste (2026-12-21): o S do codigo, -ln(1-e^-x), e so metade da entropia do oscilador de Planck (falta x/(e^x-1); em x=0,6: 0,796 contra 1,526 exato). Phi_S tende a S/2 (fator 1/2 sem base termodinamica). Veredito: base correta; campo e modelo fenomenologico, corrigir S.

## Correcao 3 aplicada (2026-12-21)
S_J = -k_B integral rho_J ln(rho_J) e a entropia de von Neumann padrao — exata (puro=0, misto max=ln2) e reproduz a entropia de Planck completa no estado termico do oscilador. Correcoes: S classico vira Planck completa S/k_B = u/(e^u-1) - ln(1-e^-u) com u=x*(300/T) (o codigo tinha metade, dependencia com T invertida e violava a 3a lei); Phi_S com pesos (1+-tanh(eta*x))/2 (sem o fator 1/2 sem base). Prova: S exato em todos os pontos, T->0 => S=0, limite classico 1-ln(u). Veredito: bate com correcao. Placar: 5 batem, 2 corrigiveis, 3 nao batem. Doc: proactivity/entropia-correcao3-2026-12-21/.
