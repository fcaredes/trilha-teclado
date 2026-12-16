# Design gráfico e revisão de qualidade

Toda entrega visual (tela nova, desenho, ícone, animação) passa por esta revisão **antes** de ir para o celular do aluno. O nível de referência é o mascote (a palheta com rosto): se um desenho novo parece mais pobre que ele, não está pronto.

## Estilo de ilustração (tirado do mascote)

- **Vetor chapado, sem contorno.** Formas arredondadas, cantos suaves.
- **Três tons por superfície:** cor base, um plano de sombra do lado direito (mais escuro) e um filete de luz do lado esquerdo (mais claro).
- **Sombra suave no chão** quando o objeto "apoia" em algo.
- **Paleta da marca:** laranja `#ea580c` (`--pri`), sombra `#c2410c`, dourado `#ffc928` / `#f2b400`, tinta `#1d1416`, verde `--ok` para "certo". Pele: `#f7c9a3` / sombra `#e4a67c` / luz `#ffe3cc`. Madeira: `#f2cf96` / `#d9a865` / luz `#fff1d6`.
- **Anatomia e objetos reais têm que estar certos.** Mão esquerda vista pela palma = polegar à esquerda (pelas costas, o polegar fica à direita); guitarra elétrica = tarraxas 6 em linha; corda 1 (Mi agudo, "e") em cima na tablatura. Na dúvida, procure foto ou referência antes de desenhar.
- **Ícones de interface:** traço de 2 px no grid 24×24, `currentColor`, pontas arredondadas, mesmo peso em todos.
- Antes de desenhar do zero, procure se existe algo pronto e livre (ícones, ilustrações) que caiba no estilo.

## Regras de tela (resumo de `docs/ux.md`)

- Uma ação principal por tela, embaixo, ao alcance do polegar.
- Texto que se lê de longe (nota, acorde, contagem) grande: nota ≥ 40 px.
- Alvos de toque ≥ 40×40 px.
- Nada técnico ou ambíguo na tela ("Corda – · casa –" é exemplo do que não pode).
- Opções secundárias pequenas e ao lado do título (ícones com `aria-label`), não ocupando linha inteira.
- Animação curta (≤ 1,5 s), com propósito (mostrar progresso, recompensa), e desligada em `prefers-reduced-motion`.

## Cadeia de revisão (obrigatória)

1. **Screenshots** em 390×844 de cada estado novo (parado, tocando, selecionado, erro, vazio). Para desenhos, também em 2×.
2. **Autorrevisão** com a lista abaixo.
3. **Revisor de design**: rodar o agente `design-reviewer` (`.claude/agents/design-reviewer.md`) com os caminhos dos screenshots e o que mudou. Ele devolve problemas por gravidade.
4. Corrigir tudo que for "bloqueia" e "importante", tirar screenshot de novo e só então publicar.

### Lista de verificação

- [ ] Parece do mesmo app que o mascote (estilo, cor, peso)?
- [ ] Anatomia / objeto real correto?
- [ ] Um menino de 13 anos entende cada texto sem explicação?
- [ ] Hierarquia clara: o mais importante é o maior?
- [ ] Nada cortado, sobreposto ou desalinhado em 390 px?
- [ ] Estado selecionado claramente diferente do não selecionado?
- [ ] Contraste suficiente (texto ≥ 4,5:1)?
- [ ] A ação principal continua sendo uma só e embaixo?
