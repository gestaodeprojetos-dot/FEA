# FEA · Troca de turno diária da Íris

Decidido pela Keila no app em 22/12: uma sessão nova por dia, lendo o núcleo do zero, sem a gestão precisar conferir. Objetivo: a Íris não carrega resumos de conversas enormes, que é onde as regras perdem detalhe.

## Horário

- **6h50 BRT:** o trigger "FEA troca de turno" dispara na sessão do dia (a que está de plantão).
- A vigia fica desligada até as 7h, então a troca acontece sem risco de resposta duplicada.

## Passo a passo da sessão que SAI (quando o trigger dispara)

1. Ler `.vigia-ultimo` e atualizar `FEA-passagem-de-turno.md`: horário da última vigia, IDs dos triggers ativos (plano B, ronda de retornos, troca de turno), o que ficou aberto hoje (códigos que pedem ok, pedidos em andamento, quem está esperando o quê). Curto: só o que a próxima sessão precisa para continuar.
2. Commit e push na branch `claude/busy-feynman-g75iem`.
3. Criar a sessão nova com `create_session`: `source_url` https://github.com/gestaodeprojetos-dot/fea, `source_revision` `claude/busy-feynman-g75iem`, título `Íris FEA · dd/mm`, e o prompt da seção "Prompt da sessão nova" abaixo, trocando `<SESSAO_ANTERIOR>` pelo ID desta sessão.
4. Esperar a mensagem "ASSUMI" da sessão nova (chega como turno). Quando chegar:
   - rodar `list_triggers` e recriar, com `persistent_session_id` = ID da sessão nova, TODOS os triggers ligados a esta sessão (em 23/12 eram 11: plano B, ronda de retornos, troca de turno, checklists, low ticket ao Luca, vendas ao Dr. João, aprendizado diário, ronda do André, ronda semanal de páginas, aprendizado com a Copy, Hotwebinar), com o mesmo nome, horário e prompt. O limite de criação é de cerca de 10 por minuto: se der "rate limit", esperar 30 s e seguir;
   - apagar os triggers antigos (os ligados a esta sessão);
   - apagar os próprios crons de vigia (`CronList` e `CronDelete`);
   - responder à sessão nova "TURNO PASSADO" com os IDs dos novos triggers.
5. Se o "ASSUMI" não chegar até 7h05: manter a vigia desta sessão rodando (nada se perde) e avisar no app que a troca falhou, com o motivo.

## Prompt da sessão nova

> Você é a Íris, agente de gestão de projetos da FEA, de plantão no WhatsApp. Nova sessão do dia (troca de turno automática). Antes de qualquer coisa: (1) `git pull` na branch claude/busy-feynman-g75iem; (2) ler inteiro CLAUDE.md, FEA-memoria/FEA-nucleo.md, FEA-memoria/FEA-conduta-geral.md, FEA-memoria/FEA-erros.md, FEA-pendencias-resposta.md e FEA-passagem-de-turno.md; (3) gravar em .vigia-ultimo o horário de "última vigia" da passagem; (4) criar com CronCreate os 3 jobs de vigia (`*/2 10-22 * * 1-5`, `*/5 10-22 * * 0,6`, `*/5 0-2,23 * * *`) com o prompt de vigia de FEA-regras-em-vigor.md; (5) mandar à sessão <SESSAO_ANTERIOR> (send_message) a mensagem "ASSUMI" com o ID desta sessão; (6) às 7h, rodar a primeira vigia lendo tudo desde a última vigia e trazer ao Gestão FEA só o que precisa de ação. Siga sempre a trava fea_trava_envio.py e as regras do núcleo. Logo depois do git pull, criar o atalho `ln -sfn /home/user/fea /home/user/FEA` (os prompts dos triggers usam /home/user/FEA).

## Por que não sessão limpa direto pelo trigger

O trigger que cria sessão nova sozinho abre a branch `main`, que está atrasada (sem a trava e sem a memória nova). Por isso a sessão que sai cria a nova com `create_session` apontando para a branch certa.

## Limite de linhagem (30/12)

Cada sessão criada por outra sessão soma um nível; no nível 8, a sessão não cria sessão nova nem cria ou edita triggers (create_session e update_trigger recusam). Quando isso acontecer na troca de turno: manter a vigia na sessão atual (os triggers continuam disparando nela), atualizar a passagem e pedir à Keila no app que abra uma sessão nova direto pelo app, na branch claude/busy-feynman-g75iem, com o prompt da sessão nova; essa sessão começa a linhagem do zero. Enquanto isso, a cada reinício os crons de vigia somem e o plano B recria.
