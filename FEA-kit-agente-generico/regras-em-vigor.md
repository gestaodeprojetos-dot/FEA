# Regras em vigor: rotinas

## Vigia do WhatsApp

Prompt da vigia (usar igual em todos os jobs):

> Vigia do plantão (CLAUDE.md). Ler .vigia-ultimo, rodar novidades do WhatsApp desde esse horário menos 30 s (grupos e privados, somente_grupos false), responder ou encaminhar conforme o CLAUDE.md e gravar o UTC atual em .vigia-ultimo. Sem novidade: uma linha só.

Jobs (CronCreate, horário UTC; ajustar ao fuso do cliente). Exemplo para Brasília, 7h às 23h59:

- `*/2 10-22 * * 1-5` (dias úteis, de 2 em 2 min)
- `*/5 10-22 * * 0,6` (fim de semana, de 5 em 5 min)
- `*/5 0-2,23 * * *` (noite, de 5 em 5 min)

## Plano B (trigger de hora em hora)

> Rodar CronList. Se não houver job de vigia, recriar os jobs acima e rodar uma vigia desde .vigia-ultimo. Se existem: uma linha.
