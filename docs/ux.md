# Regras de experiência (UX)

Versão completa: documento "Trilha da Guitarra – Revisão de UX" no Claude.

## Para quem

13 anos, foco curto, pouca motivação, celular apoiado a ~1 m, as duas mãos na guitarra.

| Condição | Regra |
| --- | --- |
| Foco curto | Uma tarefa por tela. Lições de 4–6 min, passos de 1–2 min. |
| Mãos ocupadas | Durante a execução nada exige toque: o app conta, acende e avança sozinho. |
| Celular longe | Nota, acorde e contagem em letra grande (> 48 px). |
| Pouca motivação | 2 toques até a primeira nota. Recompensa logo no fim de cada lição. |
| Leitura cansa | No máximo uma frase de instrução por passo. |
| Erra e desanima | "De novo" sempre livre. Nunca tirar XP. |

Princípio: **o app decide o próximo passo e o aluno só confirma**. Escolha livre fica em Praticar.

## Fluxo principal

1. Abre o app → Trilha, com a meta do dia (anel de minutos) e "Continuar: próxima lição".
2. Continuar → lição em tela cheia (X para sair, barra de progresso, sem barra inferior).
3. Cada passo: um botão grande embaixo ("Começar"); depois "Saiu limpo?" → De novo / Consegui.
4. Tela de recompensa (+XP, minutos, sequência, mascote comemorando, confete) → Continuar.
5. Volta à Trilha com a próxima bolinha acesa.

## Hierarquia por tela

| Tela | Primeiro | Secundário | Fora |
| --- | --- | --- | --- |
| Trilha | Continuar + anel da meta | Faixa compacta (sequência, XP, prêmio); bolinhas | Requisitos, textos longos |
| Lição antes de tocar | Desenho grande + Começar | Andamento e voltas numa linha | Controles de bpm |
| Escala tocando | Nota acesa + "Corda 5 · casa 7" | Batidas, volta | Notas que não são a da vez ficam apagadas; nada de "próxima nota" (o pai pediu em 2026-12-16: um ponto de atenção só) |
| Acordes tocando | Acorde atual grande | Próximo acorde com "troca em 2" (pisca amarelo na última batida) | Sequência numa linha pequena |
| Técnica | Animação + legenda do movimento | Tablatura com a coluna da vez acesa | — |

Um só botão de cor forte por tela, sempre embaixo. Secundários com contorno. Sair é um X discreto.

## Metas

- Meta do dia = minutos com o metrônomo ligado (padrão 20, os pais mudam).
- 5 min no dia já contam para a sequência. Domingo sem treino não quebra a sequência.
- XP: lição +10, desafio dourado +5, meta do dia +10, quiz até +10 (2 por dia), prova +50.

## Ergonomia

Toque ≥ 48 px (principal 62 px), cor nunca sozinha (tamanho/contorno/✓ juntos), Wake Lock durante a lição, aviso do modo silencioso do iPhone, animações param com "reduzir movimento".

## Metrônomo e cascata (2026-12-16)

Metrônomo livre com os mesmos controles da guitarra: compasso, som, aparência digital ou analógica, subdivisão, volume, acento e realce. Preferências aditivas em S.met, sem alterar o pulso dos exercícios. Todos os compassos estão disponíveis no metrônomo livre. Marcar andamento usa a média dos últimos toques.

A cascata usa as posições reais das teclas no SVG, incluindo a centralização e a redução do teclado. O alinhamento é recalculado ao girar ou redimensionar a tela.

Na partitura, o bequadro cancela uma alteração anterior no mesmo compasso e na mesma pauta. A contagem se renova na barra de compasso e respeita as repetições do exercício. A grafia muda; alturas, ritmo e progresso continuam os mesmos.
