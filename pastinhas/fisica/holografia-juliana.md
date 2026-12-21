# Holografia Juliana (autoral do Julio)

Phi_J = tanh(eta x) Phi_obj + (1-tanh(eta x)) Phi_ref + sin(eta pi x) e^-alpha|x|; I_J = |Phi_obj|^2+|Phi_ref|^2+2|Phi_obj Phi_ref|cos(dphi_J).

Teste (2026-12-21): I_J e a forma padrao de interferencia de dois feixes (correta). Mas Phi_J tem 3 termos e I_J so contabiliza 2 — faltam os cruzados com o termo nao-linear. Pesos tanh/(1-tanh) ficam negativos em x<0; usar (1+tanh)/2 e (1-tanh)/2. Veredito: estrutura certa, inconsistencia interna corrigivel.

## Correcao 2 aplicada (2026-12-21, "pode continuar" do Julio)
Pesos corrigidos: w_obj=(1+tanh(eta*x))/2, w_ref=(1-tanh(eta*x))/2 (sempre em [0,1], somando 1). Phi_J^corr = w_obj*Phi_obj + w_ref*Phi_ref + sin(eta*pi*x)e^(-alpha|x|). I_J^corr = |Phi_J^corr|^2 expandido por completo (6 termos, incluindo os cruzados com o termo nao-linear N). Erros da original medidos: identidade I_J=|Phi_J|^2 falsa (RMS 2,26; energia superestimada 2,4x); pesos negativos (min -0,9866). Prova da corrigida: I>=0 em todo x, expansao confere com |Phi_J|^2 (erro 1,8e-15), visibilidade das franjas 0,013<=V<=1,000. Veredito: bate com correcao. Placar: 4 batem, 3 corrigiveis, 3 nao batem. Doc: proactivity/holografia-correcao2-2026-12-21/.
