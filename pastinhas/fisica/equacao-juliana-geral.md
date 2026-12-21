# Equacao Juliana geral (autoral do Julio)

Phi = A [ tanh(eta x)(Psi+phi)/2 + sin(eta pi x) e^-alpha x ]. Interpolador suave entre regime quantico e classico — a assinatura do Julio em todas as teorias dele.

Teste (2026-12-21): funcao limitada e bem-comportada, mas sem fenomeno-alvo declarado nao ha teste contra dados (a validacao do codigo compara a equacao com ela mesma + ruido). Veredito: ferramenta de interpolacao valida; vira teoria testavel quando declara a grandeza fisica e um dado para comparar, como no tunelamento.

## Correcao 5 aplicada (2026-12-21)
Original Phi = A[tanh(eta*x)(Psi+phi)/2 + sin(eta*pi*x)e^(-alpha*x)]: nao interpolava (peso max 0,5, regimes opostos somem, explode para x<0: e^(-alpha*x)=8103 em x=-30). Corrigida: Phi^corr = [(1-tanh(eta*x))/2]Phi- + [(1+tanh(eta*x))/2]Phi+ + B sin(eta*pi*x)e^(-alpha|x|). Fenomeno-alvo: parede de dominio (kink de Landau phi^4 / parede de Bloch). Prova: limites exatos, pesos [0,1] somando 1, energia de gradiente finita 1,1626; com eta=1/raiz(2) identica ao kink exato (erro 2,22e-16); ajuste livre devolve eta=0,707107. Previsoes: largura 10-90% = 4,3944 (medido 4,3940); pico da oscilacao x*=0,8799 (numerico 0,8800). B e alpha sao fenomenologicos a medir (estatuto Friedel). Veredito: bate com correcao. Placar: 6-1-3. Doc: proactivity/equacao-geral-correcao5-2026-12-21/.
