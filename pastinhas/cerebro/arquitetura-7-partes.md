# Arquitetura: seu cérebro em 7 partes

Ideia do Julio (22/12/2026): "7 VMs, 1 para cada parte do cérebro."
A ideia é boa; só trocamos VM por processo leve. VM é casa inteira
para cada cômodo e brigaria com o Mixxx (a rádio engasgou assim em
21/12). Processo leve é cômodo separado na mesma casa.

## As 7 partes (suas pastas de hoje)

Percepção 125 · Interpretação 1 · Planejamento 0 · Decisão 7 ·
Execução 50 · Validação 22 · Conclusão 88 registros.

```
ouvintes/site ──> [1 Percepção] ──> [2 Interpretação]
                                        │
                                        v
[7 Conclusão] <── [6 Validação] <── [5 Execução]
      ^                                  ^
      │                                  │
      └──── [4 Decisão] <── [3 Planejamento]
```

## Regras de cada parte

- Um processo leve por parte, com fila própria (arquivos).
- Partes conversam por fila/arquivo, nunca chamada direta pesada.
- Teto de CPU em cada uma; prioridade baixa, atrás do Mixxx.
- Se uma parte cair, as outras seguem e a rádio não para.
- Transmissão primeiro, sempre. Nada aqui toca o Mixxx.

## Implantação, devagar e reversível

1. Planejamento primeiro: é a parte mais vazia (0) e não
   interfere no que já funciona.
2. Depois Interpretação (1), que alimenta o Planejamento.
3. Uma parte por vez, provada em laboratório, com rollback.
4. Só vira produção com revisão do Muse e sim do Julio.

## O que NÃO fazer

- VM por parte (peso demais, rádio engasga).
- Processo sem teto de CPU.
- Mexer na transmissão ou no que já funciona.

Desenho aprovado pelo Julio em 22/12/2026. Implementação: depois,
em etapas. Rádio Tatuapé FM, criada por Julio Cesar Campos Machado.
