# FEA · Second brain (porta de entrada)

Mapa dos dois "segundos cérebros" da Íris. Cada um fica em uma pasta própria e só é aberto quando o assunto pede. Nada de um cérebro entra na pasta do outro.

| Cérebro | Pasta | Para que serve | Quando abrir |
|---|---|---|---|
| Gestão de projetos | `FEA-memoria/` (regras) + arquivos de estado na raiz | Como a Íris opera: regras, pessoas, rotinas, erros, pendências | Sempre: início de sessão, ronda, antes de agir |
| Mentoria (Elite Mentoring) | `FEA-second-brain-mentoria/` | O que foi ensinado nas aulas ao vivo da mentoria | Só quando a pergunta for sobre conteúdo da mentoria |

Criado em 23/12/2026 a pedido da gestão (app). Quem cria, muda ou retira regra continua sendo só a Keila e a Gabi.

---

## 1. Cérebro da gestão de projetos

O cérebro da gestão já existia e continua nos mesmos caminhos (os agendamentos da Íris apontam para eles, então nenhum arquivo foi movido). Este mapa só mostra as camadas.

### Camada 1: núcleo (lido em toda sessão e em toda ronda)

| Arquivo | Conteúdo |
|---|---|
| `CLAUDE.md` | Identidade da FEA, tom de voz, linha vermelha, equipe, calendário, ClickUp; núcleo e tabela "Antes de agir, leia" no fim |
| `FEA-memoria/FEA-nucleo.md` | As 35 regras que nunca podem falhar |
| `FEA-memoria/FEA-conduta-geral.md` | Como decidir sozinha, conferir, afirmar status, adaptar material |
| `FEA-memoria/FEA-erros.md` | Uma linha por erro apontado e a regra que nasceu dele |

### Camada 2: regras por assunto (lidas antes de agir no assunto)

| Assunto | Arquivo |
|---|---|
| Mensagens (formato, validação, privado) | `FEA-memoria/FEA-mensagens.md` |
| Pessoas e números | `FEA-memoria/FEA-pessoas-e-numeros.md` |
| Grupos de WhatsApp | `FEA-memoria/FEA-grupos.md` |
| Luca e Dr. João | `FEA-memoria/FEA-luca-e-drjoao.md` e `FEA-banco-respostas-luca.md` |
| ClickUp e demandas | `FEA-memoria/FEA-clickup-e-demandas.md` |
| Páginas e web | `FEA-memoria/FEA-paginas-e-web.md` |
| Copy, artes e vídeo | `FEA-memoria/FEA-copy-e-artes.md` |
| Comercial, Hotmart, Clint e CS | `FEA-memoria/FEA-comercial-e-cs.md` |
| Disparos e Automação | `FEA-memoria/FEA-disparos-e-automacao.md` |
| Produtos, perpétuos e lançamentos | `FEA-memoria/FEA-produtos-e-lancamentos.md` |
| Drive, documentos, planilhas e briefing | `FEA-memoria/FEA-drive-e-documentos.md` |
| Relatórios, rotinas, agendamentos e vigia | `FEA-memoria/FEA-relatorios-e-rotinas.md` |

### Camada 3: estado vivo (muda todo dia)

| Arquivo | Conteúdo |
|---|---|
| `FEA-passagem-de-turno.md` | O que a sessão que sai deixa para a que entra |
| `FEA-pendencias-resposta.md` | Só o que ainda espera resposta ou ação |
| `FEA-pendencias-arquivo.md` | Pendências já resolvidas, uma linha cada |
| `FEA-indice-entregas.md` | Toda entrega feita, com o link do Drive |
| `.vigia-pendencias.md`, `.vigia-lembretes.md` | Controle interno da vigia |

### Camada 4: operação da própria Íris

| Arquivo | Conteúdo |
|---|---|
| `FEA-abertura-plantao.md` | Texto de abertura de sessão nova |
| `FEA-troca-de-turno.md` | Troca de turno diária |
| `FEA-vigia-leve.md` | Divisão entre vigia e sessão principal |
| `FEA-regras-em-vigor.md` | Prompt da vigia |
| `fea_trava_envio.py` | Trava que confere toda mensagem antes de sair |

### Camada 5: como fazer (skills) e por que mudou (histórico)

- Skills em `.claude/skills/fea-*`: agente-gestao (pacote-mãe), gestao-demandas, organizacao, copy, artes, paginas, revisor-paginas, revisor-luca, whatsapp-uazapi, wordpress, edicao-reels, revisao-reels.
- Histórico: `FEA-memoria/FEA-historico-regras.md` (regras substituídas) e `FEA-memoria/FEA-mapa-migracao.md` (de onde cada regra veio).

### Como o cérebro da gestão aprende

Regra nova ou erro apontado entra no arquivo do assunto no mesmo dia, substituindo a versão anterior (que vai para o histórico), com uma linha em `FEA-erros.md` quando for erro e commit. A ronda diária de aprendizado faz essa varredura.

---

## 2. Cérebro da mentoria

Pasta `FEA-second-brain-mentoria/`. Ler primeiro `FEA-second-brain-mentoria/FEA-indice-mentoria.md`: ele traz as regras de uso, a lista de aulas e o índice por tema. Abrir só a ficha da aula que responde a pergunta.

---

## 3. Regra de separação

1. Conteúdo de aula nunca entra em `FEA-memoria/` nem no `CLAUDE.md`. Regra de operação nunca entra na pasta da mentoria.
2. O cérebro da mentoria não é lido no início de sessão nem na vigia. Só sob demanda.
3. Um cérebro novo (outro produto, outro setor) nasce como pasta `FEA-second-brain-<assunto>/` com o próprio índice, e ganha uma linha na tabela do topo deste arquivo.
