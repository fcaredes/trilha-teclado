# Conferência dos materiais — 17/12/2026

Parte 0: as **87 imagens** do Tecladista em Foco têm resumo individual em `docs/Modelos/tecladista-em-foco/_resumos/`, preservando subpasta e nome completo. Também foram registradas as 7 descrições textuais e os 3 contêineres ZIP de cifras: 97 registros no índice local (56 feitos; 41 parciais). Os ZIPs não foram incorporados ao repertório: contêm cifras/letras e exigem seleção individual.

Na VideoAula 96, a comparação encontrou **78 resumos existentes e uma imagem faltante**: `05 (Bônus) Tudo Que Eu Sou - (Eli Soares)/08 Lista de acordes/A2 (2)/D7M(9).jpg`. Agora são 79 arquivos cobertos, com o novo resumo parcial por ausência de oitavas e divisão confiável das mãos. A lista de teclas inclui o Dó♯ vermelho sem rótulo.

Os índices `00-INDICE.md` registram cobertura e estado por arquivo. Os originais, resumos, índices locais e imagens de conferência permanecem fora do Git; nenhum material de curso é publicado.

## Critério da leitura

- Diagrama sem indicação de mão: notas em ordem grave→agudo, campos ME/MD explicitamente indeterminados. Não se inferiu mão pela abertura do acorde nem pela cor vermelha sem legenda.
- Sem referência absoluta: `oitava ?`. Sem números: `dedos ?`. A numeração genérica da mão não foi convertida em dedilhado de acorde.
- Os três resumos antigos da formação A foram corrigidos para retirar a atribuição inferida das mãos. Mantidas as notas e oitavas visíveis.
- Nos dicionários, as posições foram lidas nas teclas marcadas de cada desenho. O reconhecimento de posições serviu de auxílio à leitura visual; não se geraram notas pelas fórmulas das cifras. Preto e branco dos pontos apenas contrastam com a tecla de fundo.
- Reconferências após lotes: formação A imagem 1; add9 imagem 8; sus4 imagem 5; 7 imagem 2; 7M imagem 6; pentatônica imagem 6; dicionário 1 imagem 1/p.38; dicionário 2 imagem 6/p.25; dicionário 3 imagem 6/p.13. Nos lotes dos dicionários foi comparada a sequência de pontos com cada tecla, preservando divergências da fonte.

## O que continua pendente por falta de informação

| Material | Limite encontrado | Consequência |
| --- | --- | --- |
| TEF `09 Progressao`, três imagens | Só formação A maior; nenhuma divisão explícita das mãos | Não inventar formação B, cadência menor ou mãos |
| TEF `10 Blues/03 Blues -riff - descricao.md` | Só convite de WhatsApp | Blues de 12 compassos, walking bass, shuffle e riffs não estão documentados ali |
| TEF escalas diatônicas imagens 5 e 6 | Desenho vazio; sequência textual legível | Notas disponíveis; oitavas e dedos ausentes |
| TEF tabelas dos campos | Símbolo ø em tabela de tríades; campo menor com Vm | Não confundir com tríade diminuta nem atribuir V7 à tabela menor natural |
| TEF ciclo das quartas, descrição | Notas escritas, sem oitavas/mãos; cifras contraditórias em alguns itens | Consultar itens coerentes; não corrigir os contraditórios por suposição |
| TEF dicionários, 27 imagens | Sem oitava absoluta e sem legenda de mãos; alguns desenhos/rótulos divergem | Consulta parcial; não prescrever execução desses desenhos |
| TEF penta blues, descrição | Só `1234123`, sem mão, tom ou notas | Não atribuir dedilhado à mão direita ou esquerda |
| VA96 D7M(9), imagem encontrada | Foto sem oitava e com mãos parcialmente cortadas | Não gerar execução dessa montagem |

As correções visuais e didáticas das Partes 1–4 devem conservar os acordes auditados de Samuel Murad já presentes nos níveis 11–20. Não foi encontrada nova indicação de dedos para essas montagens.

Validação da Parte 0: smoke_test.py, player_view_test.py, advanced_levels_test.py e cascade_alignment_test.py passaram. Não houve mudança visual nesta parte; os testes geraram capturas em 390×844 em tests/out. Versão do cache: teclado-v11.
