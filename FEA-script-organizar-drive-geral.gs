// FEA · Organizar Drive (auditoria de 19/12/2026) · produtos, lançamentos e 1. Gestão
// Como usar: script.google.com > Novo projeto > colar tudo > Salvar > Executar "organizarDrive" > autorizar.
// Só MOVE. Não apaga, não renomeia, não muda compartilhamento.
// Planilhas (Sheets e .xlsx) ficam de fora por padrão (regra: não mover planilha sem ok da gestão).
// Para movê-las também, troque MOVER_PLANILHAS para true antes de executar.
// O CPX está no outro script (FEA-script-organizar-drive-cpx.gs).

const MOVER_PLANILHAS = false;

// [id do arquivo ou pasta, id da pasta-mãe, início do nome da subpasta de destino]
const MOVER = [
  // Latam dentro do Brasil
  ['1pNPNkeoCM1RCb0555Q2BcDuAz1PJwUMSl6QB3uqwhvE', '1SCgycvKaW2xmpi75uWo7VpuQ0QV3Y3iS', '3.'], // Intercorrências LATAM pesquisa -> Latam / 3. Pesquisa
  // Soltos na raiz de 2. Produtos
  ['1zlO6vme5s8MrtytzWLF7RJnl4TiFTCmVvMrdAB1g-RE', '1CsG9GhSb7NzmP2lCDFxq0frUIGxKqpHT', '8.'], // pesquisa CTX -> CTX / 8. Automação
  ['1ET7jbR3Qy894_rOIsN2pxg6SI4oJAsl-mt7Pt_oUnt0', '1KZMvq-qP5lCxzBldIT1O8Hz2P_1dTvBS', '3.'], // pesquisa Olheiras -> Olheiras / 3. Pesquisa
  ['11r0Gvs8IpbpiOK_EsvkmcBOVL8BGEy-_O7DgARJUelw', '1uJSLzLpOOPVT1VH3LHbNZbN33N1vxRiv', '6.'], // Tags Clint low ticket -> 1. Gestão FEA / 6. Perpétuo
  ['1RmvcfK7Tmn8-x74Hx0uTimWmq1JylerProTUZ1KqCqQ', '1uJSLzLpOOPVT1VH3LHbNZbN33N1vxRiv', '6.'], // Checklist listboss atualizado
  ['1QnFP4Xlcp3hbxkQZC85aXmxbh_K-GhhEjBY50HxKdC8', '1uJSLzLpOOPVT1VH3LHbNZbN33N1vxRiv', '6.'], // Checklist listboss ANTIGA
  // CTX Brasil
  ['1MesaAjscqx9UbYfQUbMLaRaTeosxZspR', '1CsG9GhSb7NzmP2lCDFxq0frUIGxKqpHT', '6.'], // PDF design vendas B -> 6. ID VISUAL
  ['1Gj3YDvRo5HSoOs-KW66JexdK8Y_WsJdO', '1CsG9GhSb7NzmP2lCDFxq0frUIGxKqpHT', '3.'], // Briefing CTX.docx -> 3. Copy
  // Intercorrências Latam
  ['16h6k9gBh1mltf1U7q8w2myqsC-U3X8QVmE93WI5S_dI', '1SCgycvKaW2xmpi75uWo7VpuQ0QV3Y3iS', '1.'], // textos para adaptar -> 1. Copy
  // Master Bio 12/26
  ['1e42SLCx9I_tqPmIeNS2Fsc3SWee7VKeI', '1u5maLF5UoGRjbDxkQqp-NxYf0bsBnV4N', '3.'], // Painel pesquisa PDF -> 3. PESQUISA
  ['1lsgPcNezEjVYWmXg2UbqueTAqWf5fT_LLtobxFTAJlY', '1u5maLF5UoGRjbDxkQqp-NxYf0bsBnV4N', '3.'], // Tabelas pesquisa -> 3. PESQUISA
  // 2026
  ['1ptHXMUT9SQvIlBEFhSev4LmtcFX_Js6j', '18ZDI9-zJwkiO7eCPyjJ-Og6gv5hLCFYH', '5.'], // Análise FEP 2.0 x BFV26 -> 5. BLACK FRIDAY 10/26
  // Elite Mentoring
  ['1GfrGojli8fRRY_M9u8m4abaX4hnUpZOK', '1uNNplZqj2ejN5tHfzd8uCC-tta-Wqmwd', '0.'], // escopo Sessão Estratégica PDF -> PERPÉTUO / 0. PLANEJAMENTO
  // Elite Experience 12/26 (planilhas: só com ok da gestão)
  ['121Ev2d1eN-0cAJmyajbKkxRZQ62mMs-1ff1fLA6sHdE', '19EcKlX3rmF4L-l-DHU4sjb7B4hq_caaW', '11.'], // Aplicações
  ['1G1rbAN1uwtmAxyYS5pNDsC8KKFaozfPI747tBEW9-Gk', '19EcKlX3rmF4L-l-DHU4sjb7B4hq_caaW', '11.'], // Controle de Ingressos
  ['18O4d0lAw0YrFzucsaLK66ZZAwWiLxOZQtMlx8uHocAQ', '19EcKlX3rmF4L-l-DHU4sjb7B4hq_caaW', 'Manual'], // Cópia de Copie Manual do aluno -> Manual do Aluno
  // Webinário Gravado FEB Latam
  ['1rDRo9A7e_5765jGZawo00okB1gCw7bJR', '1PCzXI1aflKnAquekTVjP2TJWo8GgXvx1', '15'], // Plano de disparos LATAM .xlsx -> 15 . AUTOMAÇÃO
  ['1vrP_LZd8V-8koiB2tZJBB85kZ8hwS7lmlI-9MiNvsuA', '1PCzXI1aflKnAquekTVjP2TJWo8GgXvx1', '15'], // Doc para captação - Automação
  ['1Su0tymgxTS0BDqpgMvPjMLmDDJSqf4B7', '1PCzXI1aflKnAquekTVjP2TJWo8GgXvx1', '16.'], // chat-de-comentario.xlsx -> 16. HOTWEBINAR
  ['1TI6SGP_X_VOw5XaIdLKp-ZZtaLSiK1_CcSqGhdCJasU', '1PCzXI1aflKnAquekTVjP2TJWo8GgXvx1', '8.'], // Demandas LATAM -> 8. OPERAÇÃO
  ['1DJ-eZPXZ59rc572OQrV42l7guh4tFkB7', '1PCzXI1aflKnAquekTVjP2TJWo8GgXvx1', '14.'], // pasta Perpétuo FEB-2026...-001 -> 14. REFERÊNCIAS
  ['1H01AGQiSQ3ttQDu38C04W1DI7aKZ14V1', '1PCzXI1aflKnAquekTVjP2TJWo8GgXvx1', '14.'], // pasta Webinário-2026...-001 -> 14. REFERÊNCIAS
  // 1. Gestão FEA
  ['1XUhXZx2_F1s3FrnxWbIf8jiL1F6jEQGW', '1uJSLzLpOOPVT1VH3LHbNZbN33N1vxRiv', '1.'], // Equipe . FEA.xlsx -> 1. Gestão
  // Raiz do Drive compartilhado
  ['1V2fw5Zl8JQr-TJ-SiBGxGda3bb7vupyo', '1ztwjgguHK3VdDHG-j2E5CL4ViGglwpv-', 'Elite Injectors'], // Termo de Comparecimento.docx -> 2. Produtos / Elite Injectors Congress
];

function subpasta(paiId, prefixo) {
  const it = DriveApp.getFolderById(paiId).getFolders();
  while (it.hasNext()) {
    const f = it.next();
    const nome = f.getName().trim();
    if (nome.toLowerCase().startsWith(prefixo.toLowerCase())) {
      const prox = nome.charAt(prefixo.length);
      if (!/[0-9]/.test(prox)) return f; // "1." não pega "11."
    }
  }
  return null;
}

function item(id) {
  try { return {obj: DriveApp.getFileById(id), pasta: false}; }
  catch (e) { return {obj: DriveApp.getFolderById(id), pasta: true}; }
}

function organizarDrive() {
  MOVER.forEach(([id, pai, prefixo]) => {
    try {
      const it = item(id);
      const nome = it.obj.getName();
      if (!it.pasta && !MOVER_PLANILHAS) {
        const tipo = it.obj.getMimeType();
        if (tipo === MimeType.GOOGLE_SHEETS || /spreadsheetml|ms-excel/.test(tipo)) {
          Logger.log('PLANILHA (pulada, precisa de ok): ' + nome); return;
        }
      }
      const destino = subpasta(pai, prefixo);
      if (!destino) { Logger.log('SEM PASTA "' + prefixo + '" para: ' + nome); return; }
      it.obj.moveTo(destino);
      Logger.log('OK  ' + nome + '  ->  ' + destino.getName());
    } catch (e) {
      Logger.log('ERRO ' + id + ': ' + e.message);
    }
  });
}
