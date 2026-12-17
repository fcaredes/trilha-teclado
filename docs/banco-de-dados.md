# Banco de dados (opcional) — Firebase, plano gratuito

## Identificação dos instrumentos na Disputa (17/12/2026)

**Entrada em outro app com o mesmo login:** o Firebase pode reconhecer o criador do grupo em uma instalação que ainda não tem cadastro local. A entrada importa a senha protegida do grupo e conclui o cadastro tanto para o criador quanto para convidados. A conferência de senha usa esse resumo criptográfico também para o criador; nenhuma senha temporária libera a Área do coordenador. Uma senha local anterior é preservada para restaurar ao sair. Criar outro grupo a partir dessa configuração conserva a senha protegida, sem tratar o marcador interno de cadastro como senha. `tests/join_test.py` reproduz o retorno indevido ao cadastro e cobre os quatro casos (criador/convidado, com/sem configuração local), recarga, senha errada/certa e preservação do XP, usando Firebase simulado.

Os três apps reconhecem `guitarra`, `bateria` e `teclado` no campo `inst`. Cada participante aparece com o mascote do seu instrumento antes do nome, inclusive em grupos com um único instrumento. As imagens são versões estáticas dos desenhos originais dos apps, guardadas em `icons/mascote-*.svg` e incluídas no cache offline. Registros antigos sem `inst` continuam identificados como guitarra. Esta mudança não altera os documentos do Firebase, os grupos, as posições, os empates, o XP ou as aprovações.

**Não é obrigatório.** Sem banco, o app guarda tudo no próprio celular (`localStorage`) e tem o código de backup na área dos pais. O banco serve para duas coisas:

1. O progresso não se perder se o celular quebrar ou for trocado.
2. Os pais acompanharem e **aprovarem a prova do próprio celular**, sem pegar o celular do filho.

## Projeto criado (2026-12-10)

Projeto **trilha-guitarra** na conta Google do coordenador. Login **anônimo** ativo (sem limpeza automática), Firestore Standard em **southamerica-east1 (São Paulo)** no modo de produção (tudo fechado até as regras da Disputa entrarem), sem Analytics e sem Gemini. Domínio autorizado: `fcaredes.github.io`.

Configuração do app Web (não é segredo; vai dentro do `index.html`):

```js
const FB={apiKey:"AIzaSyAAWEjmRDE-fV6d82fF7vqBZyzyxyobvVw",authDomain:"trilha-guitarra.firebaseapp.com",projectId:"trilha-guitarra",
  storageBucket:"trilha-guitarra.firebasestorage.app",messagingSenderId:"568408188261",appId:"1:568408188261:web:3f426c990893ad3311ad8c"};
```

## Por que Firebase (Spark) e não Supabase

- O plano Spark do Firebase é gratuito, não pede cartão e tem cotas que sobram para uma família (Firestore com 1 GiB armazenado e 20 mil gravações por dia).
- O plano gratuito do Supabase pausa projetos que ficam uma semana sem uso. Se ele tirar férias da guitarra, o banco "dorme" e alguém precisa reativar pelo painel.

Confira as cotas atuais em firebase.google.com/pricing antes de começar, porque elas mudam.

## Modelo

```
families/{familyId}
  name, createdAt
  parents: [uid...]           # contas dos pais (login com Google)
  students: [uid...]          # celular do filho (login anônimo, vinculado por código)
  inviteCode                  # 6 dígitos, válido por 15 min, para vincular o celular do filho

families/{familyId}/progress/{studentUid}
  state: string               # o mesmo JSON do localStorage (S), já com upd (timestamp)
  upd: number

families/{familyId}/exams/{examId}
  level, requestedAt, status: 'pending' | 'approved' | 'notyet', decidedBy, decidedAt, note
```

## Fluxo

1. O pai faz login com Google em "Pais → Conectar família" e recebe um código de 6 dígitos.
2. No celular do filho, "Pais → Conectar a uma família" → digita o código → login anônimo vinculado.
3. O app continua salvando no `localStorage` e, quando há internet, envia `state` para `progress/{uid}` (o mais novo por `upd` vence; uma gravação a cada mudança, com espera de 2 s).
4. "Pedir prova" cria um documento em `exams` com `status:'pending'`. O celular do pai mostra a notificação dentro do app e os botões Aprovar / Ainda não. O celular do filho escuta o documento e libera o nível quando vira `approved`.
5. A senha local continua valendo para aprovar na hora, no celular do filho.

## Regras de segurança (resumo)

- Só quem está em `parents` ou `students` lê a família.
- O aluno só escreve no próprio `progress/{uid}` e só cria `exams` com `status:'pending'`.
- Só pais mudam `status` de `exams` e editam `parents`/`students`.

## Configuração

O Claude Code consegue gerar tudo: projeto Firebase (o pai cria pelo console com a própria conta), `firebase.js` carregado de CDN, regras em `firestore.rules` e telas de conectar família. As chaves do Firebase para web são públicas por natureza; a proteção vem das regras.
