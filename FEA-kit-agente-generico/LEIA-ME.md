# Kit · Agente de gestão de projetos no WhatsApp (Claude Code)

Modelo genérico para montar, em qualquer conta e para qualquer cliente, um agente que fica de plantão no WhatsApp com memória organizada, trava antes do envio e troca de turno diária.

## O que vem no kit

| Arquivo | Para que serve |
|---|---|
| `CLAUDE.md` | Identidade, núcleo de regras e índice. Lido em toda sessão |
| `memoria/` | Uma versão atual de cada regra por assunto, registro de erros e histórico |
| `trava_envio.py` + `trava-config.json` | Confere toda mensagem antes de sair e bloqueia o que quebra regra |
| `.claude/settings.json` | Liga a trava antes de cada envio e recria a vigia quando a sessão reinicia |
| `regras-em-vigor.md` | Prompt e horários da vigia e do plano B |
| `troca-de-turno.md` + `passagem-de-turno.md` | Sessão nova por dia, lendo o núcleo do zero |
| `pendencias.md` | Tudo que espera ok ou retorno |

## Como montar (cerca de 30 min)

1. **Repositório:** criar um repositório no GitHub e copiar todo o conteúdo desta pasta para a raiz dele.
2. **Preencher:** trocar tudo o que está entre colchetes no `CLAUDE.md`, `memoria/` e `troca-de-turno.md`; preencher `trava-config.json` com os números e grupos reais; trocar `NOME_DO_CONECTOR_WHATSAPP` no `.claude/settings.json` pelo nome do conector usado.
3. **Conta do Claude:** em claude.ai/code, conectar o GitHub (com acesso ao repositório) e os conectores necessários (WhatsApp, gestor de tarefas, Drive).
4. **Sessão:** abrir uma sessão nova com esse repositório e colar:

> Leia inteiro o CLAUDE.md, memoria/nucleo.md, memoria/erros.md, pendencias.md, regras-em-vigor.md e troca-de-turno.md. Depois crie a vigia (jobs de regras-em-vigor.md), o plano B de hora em hora e a troca de turno diária, seguindo esses arquivos. Ao final, me diga o que ficou ativo.

5. **Teste da trava:** pedir ao agente uma mensagem de teste com uma palavra proibida para um grupo de teste e conferir que ela é bloqueada.

## Como o agente melhora com o tempo

- Erro apontado pela gestão: uma linha em `memoria/erros.md` e a regra no arquivo do assunto.
- Erro que se repete e pode ser checado por programa: vira regra nova na trava.
- Regra que muda: a versão antiga vai para `memoria/historico-regras.md`, o arquivo do assunto fica sempre com uma só.

## Cuidados

- **Um número de WhatsApp, um agente de plantão.** Duas sessões ou duas contas vigiando o mesmo número respondem em dobro.
- Agendamentos (vigia, triggers) são presos à conta e à sessão: cada conta cria os seus.
- Senha e token nunca vão para o repositório.
