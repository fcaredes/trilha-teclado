# Trilha do Teclado — instruções para o Claude Code

App de estudo de teclado no estilo Duolingo, irmão da Trilha da Guitarra e da Trilha da Bateria (mesmo visual, mesmas regras, mesma Disputa). Aluno iniciante do zero; estilos louvor/gospel, pop/MPB e jazz/neo soul. Os pais aprovam a passagem de nível com uma senha. Tudo em português do Brasil.

Leia também: `docs/curriculo.md` (o que ensinar, em que ordem e **de qual aula de qual curso**), `docs/cursos-indice.md`, `docs/ux.md`, `docs/design.md`, `docs/banco-de-dados.md`.

## Regras que não mudam

- **Sem etapa de build no app publicado.** O app é o `index.html` (HTML + CSS + JS), mais `sw.js`, `manifest.webmanifest` e `icons/`. GitHub Pages.
- **Tema claro fixo.** Laranja `#ea580c` (`--pri`), dourado `#ffc928` para "agora" e "concluído", vermelho só para erro. Mão direita = laranja, mão esquerda = azul.
- **Uma ação principal por tela**, embaixo. Durante a execução nada exige toque.
- **Letra grande para o que se lê de longe** (nota, acorde, contagem).
- **Nunca tirar XP nem punir erro.**
- **Não quebrar o progresso salvo.** Chave `trilha-teclado-v1`. Campo novo entra em `blank()`; formato novo → migração em `fixS`.
- **Nada inventado:** cada lição segue um curso do pai (fonte em `docs/curriculo.md`). Sem fonte, usar o padrão dos métodos clássicos e escrever isso.
- **Sem letras de música** nem conteúdo protegido no app. Os materiais dos cursos ficam em `docs/Modelos/` (no `.gitignore`, nunca no git).
- **Toda mudança no app → aumente `VERSION` no `sw.js`.**

## Código (index.html)

Vem da guitarra (mesmos nomes): CSS, `S`/`save`/XP/ofensiva, metrônomo `M`, `bus`, `Bd`/`bandFor` (bases), `sfx`, Disputa (`FB`, mesmo Firebase `trilha-guitarra`, `inst:'teclado'`), telas Trilha/Eu/Pais/Prova, `A` (ações).

Novo no teclado:

| Bloco | O que faz |
| --- | --- |
| `NOTES`, `PT`, `midi()`, `CQ`, `chParse`, `rh()`, `rhF`, `lhF` | Notas (C4 = 60), tipos de acorde, montagem na mão direita (tônica entre G3 e F#4, inversões) e dedos |
| `exT('C4 D4 …','1 2 …')` | Exercício em texto: `+` = juntas, `:2` = duração, `.` = pausa, dedo com `e` = mão esquerda |
| `chEv(nome,{inv,lh,lhv,ms,f,d,lo})` | Evento de acorde |
| `kbSVG`, `kbGeo`, `kbRange` | Desenho do teclado com bolinhas (laranja direita, azul esquerda, anel dourado na tônica) |
| `FALL`, `fallSetup`, `fallDraw`, `fallStart` | Notas caindo (canvas) acima do teclado; no Desafio a cascata some até 32% na 2ª volta; desligado com "reduzir movimento" |
| `pno`, `pnoAll` | Piano sintetizado |
| `P`, `setupPlayer`, `playerStep`, `posGroups` | Player (nota da vez acesa, "troca em N"); o teclado mostra a posição da mão da vez (troca quando uma tecla muda de dedo) |
| `stp`, `exLesson`, `chLesson`, `scLesson`, `acL`, `impL` | Construtores de lição; passos `info`, `learn`, `tap`, `mc`, `ear`, `imp`, `see`/`play`, `quiz` |
| `aula()`, `AU`, `vAula`, `aulaAct` | **Aula de explicação** antes da prática: o mascote explica em cartões (`m` fala, `mk`/`rg` teclado, `big`, `flow`, `tbl`, `hand`, `snd` + `arp` som, `q` pergunta, `sum` resumo). `AU[id]` entra como 1º passo da lição `id` (`buildLesson`). Uma ideia por cartão, desenho + som junto do texto, exemplo resolvido → ele tenta, pergunta no meio, resumo no fim. **Teoria só dos materiais** (fonte no topo de `AU`) |
| `SC`, `LES`, `BLOCKS`, `ROAD` | Escalas, lições e os 20 níveis (11–20 entram por `addAdvanced`/`addTechnique`) |
| `treinoNodes`, `buildTreino` | Treino do dia em trilha de dias (igual à guitarra) |
| `STY`, `hTip`, `impHTML` | Bases de improviso e dica de harmonia |
| `vPrac`, `PM` | Praticar: escalas, acordes, acompanhamento, aquecimento, improviso, metrônomo |

`index.html?test` expõe `window.T` (`S`, `UI`, `A`, `P`, `BLOCKS`, `LES`).

## Testes

```bash
python tests/smoke_test.py   # percorre todas as lições, quiz, treino, praticar, Eu e prova; falha com erro de JS; screenshots em tests/out
```

Antes de publicar: screenshots 390×844 → agente `design-reviewer` → corrigir tudo → publicar.

## Próximos passos

1. Lacunas sem fonte (ver `docs/proposta-neo-soul-e-pendencias.md`): levada de neo soul, II–V–I menor e formações A/B completas, walking bass/shuffle/riffs, diminutos de passagem, quartais/drop 2, licks. Só entram com notas, mãos e ritmo legíveis nos materiais ou duas fontes concordantes.
2. Conferir os acompanhamentos 1–5 (nível 7) com os vídeos do Tecladista em Foco.
3. Escutar o teclado pelo microfone (reaproveitar `yin()` da guitarra para notas soltas; cromagrama para acordes). MIDI pelo cabo USB (Web MIDI) também é uma opção.
