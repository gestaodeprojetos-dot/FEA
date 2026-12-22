# FEA · Regras em vigor (apontamento e prompt da vigia)

As regras da Íris saíram deste arquivo em 22/12 e estão em `FEA-memoria/`, uma versão atual e única por assunto. Ordem de leitura: núcleo no fim do `CLAUDE.md` (igual a `FEA-memoria/FEA-nucleo.md`), depois o arquivo do assunto pelo índice "Antes de agir, leia" do `CLAUDE.md`. Conteúdo antigo deste arquivo: `FEA-memoria/FEA-mapa-migracao.md` (onde cada linha foi parar) e `FEA-memoria/FEA-historico-regras.md` (o que foi substituído). Agendamentos e rotinas: `FEA-memoria/FEA-relatorios-e-rotinas.md`.

Este arquivo continua existindo porque o hook SessionStart (`.claude/settings.json`) manda recriar a vigia com o prompt abaixo.

## Prompt da vigia

Prompt de cada job da vigia (CronCreate), igual ao do Plano B (trig_012tHRnpRofTB1HMYXPStUoR), com os 3 jobs `*/2 11-22 * * 1-5`, `*/5 10-22 * * 0,6` e `*/5 0-2,23 * * *`:

```
Vigia do plantão FEA (CLAUDE.md da FEA). Ler /home/user/FEA/.vigia-ultimo, rodar novidades do WhatsApp FEA (uazapi) desde esse horário menos 30 s (grupos e privados da lista, somente_grupos false), responder/encaminhar conforme as regras do CLAUDE.md (recebido na hora, Luca prioridade, rascunhos no Gestão FEA quando a regra pedir) e gravar o UTC atual em .vigia-ultimo. Sem novidade: uma linha só.
```

Ao aplicar: núcleo e regras de `FEA-memoria/` valem em toda rodada; a divisão de trabalho entre vigia e sessão principal está em `FEA-vigia-leve.md`.

## Ao reiniciar a sessão (vigia sem buraco)

- Reinício da sessão apaga a vigia de sessão. Ao ver "worker process was restarted" ou o aviso do hook: rodar CronList, recriar os jobs com o prompt acima e rodar novidades desde o `.vigia-ultimo`, cobrindo o tempo parado. Nunca ficar parado depois de reinício (Keila, 23/11).
- Plantão desligado de 00h às 8h BRT (Keila, 27/11): a primeira rodada das 8h lê tudo o que chegou de noite e leva o resumo ao Gestão FEA. Exceção: privado do Matheus quando ele estiver trabalhando de madrugada.
- Vigia durável da conta (28/11), que sobrevive ao reinício: trig_017UDU4vUo9nJqspmrkrK7Pk (:07), trig_01Mopha2om9idkkgWd2azGQS (:17), trig_01FKyqxs59a8oH2NQwnUWu3e (:27), trig_01QMzMLWg5G5RUp6qV4MhV5i (:47), trig_016pf2YdvvC2T5dSJRA1GCGt (:57), todos 8h a 23h BRT, mais o Plano B horário trig_012tHRnpRofTB1HMYXPStUoR (:10). Ao trocar de sessão principal, apontar esses agendamentos para a nova sessão (update_trigger) ou desligá-los.
- Conferir com a gestão: os horários de cron citados no hook SessionStart incluem madrugada de 15 em 15 minutos, o que contradiz o plantão desligado de 00h às 8h (ver `FEA-memoria/FEA-relatorios-e-rotinas.md`, seção 4).
