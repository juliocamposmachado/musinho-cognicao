
## Equacao Juliana de Tunelamento (autoral do Julio, repo modern-physics-for-julio-campos-machado)
Psi_J(x) = Psi_0(x) * (1 - tanh(eta * x)) + e^(-V0 * |x|) * tanh(eta * x)
Coeficiente de transmissao Juliana: T_J(E) = T_0 * (1 - tanh(eta * E/V0)) + e^(-2*kappa*a) * tanh(eta * E/V0)
O parametro eta modula a transicao suave entre o regime quantico (tunelamento, superposicao) e o classico (reflexao total, deterministico), com decoerencia controlada na transicao. Simulacao interativa: src/components/QuantumTunnelingSimulation.tsx (barreira V0 em eV, largura a em nm).

Calibracao (2026-12-21, Muse com o sim do Julio): comparada a solucao exata da barreira retangular T=1/(1+V0^2 sinh^2(kappa a)/(4E(V0-E))). Forma original (eta=1) subestima (6-49% do exato). Com o pre-fator 16E(V0-E)/V0^2 e eta=1,53, a Juliana acompanha a exata no meio da faixa (E=0,5: 0,6275 contra 0,6293 exato), com desvio nas pontas. Ajuste fino pendente: forma com denominador sinh para colar em toda a faixa.
