# Pesquisa complementar — padrões e limites

Conferência em 17/12/2026. Esta proposta registra as decisões já implementadas na Parte 4. A pesquisa ficou limitada às lacunas dos cursos. Cada conteúdo abaixo distingue os fatos coincidentes entre duas fontes das escolhas de andamento e recorte para o aluno. Não foram importadas imagens, gravações ou partituras protegidas para o app/Git.

## Arpejo para iniciante — implementado no nível 15

**[London College of Music / University of West London, Electronic Keyboard 2026, p.7](https://lcme.uwl.ac.uk/media/nndn54qs/electronic-keyboard-2026-technical-work-sample-tests.pdf#page=7).**
O exemplo de Dó cobre uma oitava, subindo e descendo, com mãos separadas.
A direita usa 1–2–3–5–3–2–1; a esquerda, 5–4–2–1–2–4–5.
São seis colcheias e uma semínima final; o método aceita colcheias iguais e com balanço.
Foi escolhida a leitura com colcheias iguais, a 50 bpm de treino em vez dos 62 indicados no método.

**[Faber, Piano Adventures 3A, unidade 8, p.36 impressa / p.35 do PDF](https://pianoadventures.com/wp-content/uploads/sites/13/2019/11/PA-Level-3A-Theory-Answer-Key.pdf#page=35).**
O exemplo de Dó apresenta a mesma sequência de sete notas e o mesmo dedilhado da direita.
Os exemplos na clave de fá confirmam o padrão de dedos 5–4–2–1–2–4–5.
O fechamento é mais longo, em 6/8; portanto não se afirma que os dois métodos tenham o mesmo compasso.
A concordância adotada é técnica: notas, uma oitava, ida/volta e dedos; a duração escolhida é a versão simples do LCME.

**Padrão exato (`arpInicio`).** MD: Dó4 Mi4 Sol4 Dó5 Sol4 Mi4 Dó4; dedos 1 2 3 5 3 2 1. ME, em passagem separada: Dó3 Mi3 Sol3 Dó4 Sol3 Mi3 Dó3; dedos 5 4 2 1 2 4 5. As seis primeiras notas duram ½ tempo; a última, 1 tempo. Total de quatro tempos. Nenhuma mão mantém acorde enquanto a outra arpeja. O desafio apenas passa de 50 para 54 bpm.

## Hanon 1 e 2 — recortes implementados no nível 15

**[IMSLP, The Virtuoso Pianist, edição Schirmer / Theodore Baker, ca.1900, pp.2–3](https://imslp.org/wiki/The_Virtuoso_Pianist_(Hanon,_Charles-Louis)).**
A edição histórica em domínio público contém os exercícios de 1873, com compassos e números dos dedos.
Os dois primeiros compassos de cada exercício começam em Dó e Ré, em movimento paralelo à distância de uma oitava.
São oito semicolcheias por compasso de 2/4; não foram reescritas como oito colcheias em 4/4.
Foi lida a edição #91547, não uma reconstrução de memória nem um comentário de terceiros.

**[Hanon Online, exercício 1](https://www.hanon-online.com/the-virtuoso-pianist-part-i/hanon-exercise-n-1/) e [exercício 2](https://www.hanon-online.com/the-virtuoso-pianist-part-i/hanon-exercise-n-2/).**
As folhas gratuitas confirmam o contorno das notas, o 2/4 e os dedos dos dois exercícios.
O segundo exercício tem Lá como terceira nota do desenho inicial, não Fá como no primeiro.
A orientação é estudar mãos separadas antes de juntar e aumentar o andamento gradualmente.
A edição moderna foi usada para confrontar a histórica; nenhuma folha foi redistribuída.

**Hanon 1 (`hanon1`), exato.** Compasso 1: MD Dó3 Mi3 Fá3 Sol3 Lá3 Sol3 Fá3 Mi3; ME Dó2 Mi2 Fá2 Sol2 Lá2 Sol2 Fá2 Mi2. Compasso 2: MD Ré3 Fá3 Sol3 Lá3 Si3 Lá3 Sol3 Fá3; ME Ré2 Fá2 Sol2 Lá2 Si2 Lá2 Sol2 Fá2. Dedos, em cada compasso: MD 1 2 3 4 5 4 3 2; ME 5 4 3 2 1 2 3 4.

**Hanon 2 (`hanon2`), exato.** Compasso 1: MD Dó3 Mi3 Lá3 Sol3 Fá3 Sol3 Fá3 Mi3; ME Dó2 Mi2 Lá2 Sol2 Fá2 Sol2 Fá2 Mi2. Compasso 2: MD Ré3 Fá3 Si3 Lá3 Sol3 Lá3 Sol3 Fá3; ME Ré2 Fá2 Si2 Lá2 Sol2 Lá2 Sol2 Fá2. Dedos, em cada compasso: MD 1 2 5 4 3 4 3 2; ME 5 3 1 2 3 2 3 4.

Cada nota dura ¼ de uma batida de semínima; oito notas somam dois tempos. O app começa em 40 bpm e propõe 44 no desafio, escolha de estudo mais lenta que a referência de 60 do método. São somente os dois compassos iniciais, sem inventar uma volta descendente. Primeiro MD, depois ME, depois juntas. Quatro cliques de preparação antecedem a entrada; dentro da música o acento e as barras seguem 2/4.

## Blues de 12 compassos — implementado no nível 14

**[Open Music Theory 2e, Blues Harmony, seção 12-Bar Blues](https://human.libretexts.org/Bookshelves/Music/Music_Theory/Open_Music_Theory_2e_(Gotham_et_al.)/06%3A_Jazz/6.08%3A_Blues_Harmony).**
A forma básica tem três frases de quatro compassos.
Os primeiros quatro ficam no I; os quatro seguintes usam IV, IV, I, I.
O fechamento básico é V, IV, I, I, com acordes de sétima dominante.
A fonte distingue essa forma das variantes com troca rápida no compasso 2 ou preparação no último compasso.

**[University of Puget Sound, Music Theory for the 21st-Century Classroom, §12.4](https://musictheory.pugetsound.edu/mt21c/TwelveBarBlues.html).**
A tabela 12.4.1 apresenta os mesmos doze graus, separados nos grupos 1–4, 5–8 e 9–12.
Os compassos 5–6 são IV e o 9 é V; a última dupla permanece no I.
Foi adotado esse esqueleto comum, sem transformar a grade em blues de jazz com outras substituições.
Não foi importada melodia nem letra do exemplo musical citado no livro.

**Padrão exato (`bl12`).** 4/4, um acorde por compasso: `C7 C7 C7 C7 | F7 F7 C7 C7 | G7 F7 C7 C7`. Mãos juntas no tempo 1, sustentação de quatro tempos. A aplicação segue o estágio 1 de acompanhamento de Samuel Murad, Harmonia Básica p.15. ME: Dó3 / Fá3 / Sol3. MD: C7 = Dó4 Mi4 Sol4 Si♭4; F7 = Fá4 Lá4 Dó5 Mi♭5; G7 = Sol4 Si4 Ré5 Fá5. São montagens básicas da fórmula 1–3–5–♭7, já ensinada, sem dedos prescritos. Não se afirma que essas posições constem dos gráficos de forma das fontes externas. Andamento de estudo: 60, desafio 70 bpm. Sem shuffle, riff ou baixo caminhante.

## Groove: estudo de balanço de jazz — implementado no nível 12

**[Piano With Jonny, Complete Beginner Piano: 3 Essential Chords, etapa 2](https://pianowithjonny.com/piano-lessons/complete-beginner-piano-3-essential-chords/).**
A figura pública chamada Charleston tem dois ataques: no 1 e no contratempo do 2.
O primeiro é destacado; depois há pausa de colcheia e o segundo ataque sustenta até o final.
A aula sugere começar em um único acorde antes das trocas.
Foi aproveitado o padrão de acompanhamento, sem copiar a música ou o arranjo da aula.

**[Bert Ligon, Piano & Guitar Comping Rhythms, p.1, variante short-long](https://www.bandlink.org/wp-content/uploads/2016/03/CompingRhythms-1.pdf).**
O quadro distingue versões com primeira/segunda notas curtas ou longas.
A variante curto-longo coincide com a figura anterior: semínima destacada, pausa de colcheia e colcheia ligada à mínima.
As demais variações e a grade de blues da folha não foram aproveitadas.
Usa-se apenas o fato rítmico comum, com explicação e desenho próprios do app.

**Padrão exato (`balancoJazz`).** Contagem `1 e 2 e 3 e 4 e`. As duas mãos atacam no 1 por uma semínima destacada, calam no primeiro meio tempo do 2, atacam no `e do 2` e sustentam 2½ tempos. O áudio destaca a primeira semínima; o segundo ataque não repete no 3. O app usa colcheias iguais para leitura inicial, explicitamente apresentado como preparação rítmica, não reprodução do swing de uma gravação. Aplica-se às montagens documentadas de `neoBase`: Am7(11) → Dsus9 → Cm7(11) → C7M(9), um compasso por montagem. A distribuição de notas entre mãos é a dos cursos, preservada. É um estudo de **balanço de jazz**; não foi renomeado como levada autêntica de neo soul.

## Neo soul — levada específica continua pendente

**[Piano With Jonny / John Proulx, Neo Soul Piano Improv with the Pentatonic Scale](https://pianowithjonny.com/piano-lessons/neo-soul-piano-improv-with-the-pentatonic-scale/).**
Os exemplos públicos separam progressão harmônica e improviso pentatônico.
A progressão simples usa acordes longos; a estendida inclui durações diferentes e acordes alterados.
Isso não documenta uma única levada obrigatória de duas mãos que possa ser transferida sem alterações.
Nenhum acorde externo ou frase protegida substituiu as montagens e as sequências de Samuel.

**[Stijn Wauters, Neo-Soul Progressions with 9th Chords, p.2](https://jazzpianopracticesessions.com/wp-content/uploads/2022/06/neo-soul-progressions-with-9th-chords.pdf#page=2).**
A página distingue apresentação harmônica de um acompanhamento ritmado.
Na primeira barra do acompanhamento, as mãos atacam no 1 e no `e do 2`, com mudança de acorde no segundo ataque.
O primeiro valor é uma semínima pontuada, e o segundo é uma colcheia ligada à mínima.
Esse padrão não coincide integralmente com os acordes longos da outra fonte nem com a articulação curto-longo do estudo de jazz.

**Decisão:** não houve duas fontes concordantes para uma levada específica de neo soul, com os mesmos tempos, durações e papéis das mãos. `neoA`, `neoB` e `neoBase` mantêm a alternativa autorizada: 4/4, ataque das duas mãos no 1, semibreve, um acorde por compasso. O balanço de jazz fica em uma lição separada, identificado como tal.

Também foram consultados [Pianote, 3 Left-Hand Piano Rhythms](https://www.pianote.com/blog/left-hand-piano-rhythms/) e [Yamaha / Jerry Kovarsky, Mastering Syncopation](https://hub.yamaha.com/keyboards/k-how-to/mastering-syncopation/). A primeira fonte combina ataques da esquerda no 1/3 e contratempos; a segunda usa outros desenhos entre mãos, incluindo semicolcheias. Elas concordam na contagem de subdivisões e no estudo lento separado, mas não fornecem o mesmo padrão exato de neo soul. Esses exemplos não foram fundidos numa levada nova.

## Lacunas mantidas fora do ensino prescrito

Levada específica de neo soul; acordes alt sem desenho dos cursos; II–V–I menor e formação B completa; walking bass, shuffle e riffs transcritos; apojaturas; diminutos de passagem; quartais/drop 2 com oitavas; licks de 10/12/16 notas. Os conteúdos sem alturas/mãos ou sem duas referências concordantes continuam pendentes. Os ritmos de leitura escolhidos acima não são atribuídos aos MP3 dos cursos.
