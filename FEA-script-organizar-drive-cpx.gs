// FEA · Organizar Drive do CPX (Brasil e Latam) · 19/12/2026
// Como usar: script.google.com > Novo projeto > apagar o que tiver > colar tudo isto
// > Salvar > Executar "organizarCPX" > autorizar com a sua conta > ver o resultado em "Registro de execução".
// Só MOVE arquivos para as subpastas certas. Não apaga, não renomeia, não muda compartilhamento.

const CPX_BR = '1xSQ3Xa58EBFDbkCT_8Q5KNwBlG57Ygw8';     // pasta CPX (Brasil)
const CPX_LATAM = '1Xa1CTm66D906wp_zKeIP0vmMpjYPfBmU';  // pasta FEA-CPX Latam

// [id do arquivo, pasta-mãe, início do nome da subpasta de destino]
const MOVER = [
  ['1qruW7TKOpttWsulxvGZYUg-V3X6Y-2R2', CPX_BR, '5.'],            // Fluxo Manychat - CPX + FEB.docx
  ['1m5zEScXE8OgKq4wLon-RuaFoHDsvmTbIBJPiWl93Sak', CPX_BR, '9.'], // CPX - DADOS DE PESQUISA - PAG OBRIGADO
  ['1ZoRiIzav6iWoNwHpQ2iTdtUfnA2_lTH8yRFOz8m_tfg', CPX_LATAM, '3.'], // CPX LATAM - DADOS DE PESQUISA DE LEADS
  ['11-Py-XqJVWpD16iM-akPHJoTKUrOKpVX', CPX_BR, '12.'],           // dep-11-cpx.webp
  ['1XmWsoBHMGYhkcdKGg5VcmD4sjZsTXRRD', CPX_BR, '12.'],           // dep-10.2-cpx.webp
  ['1eiFG6XSpIXrHBHMksiRxxB9kQCJbU50l', CPX_BR, '12.'],           // cpx-r-1.webp
  ['1VOn2bf4412mvuO2zWFlvjTUhwBJRfJTr', CPX_BR, '12.'],           // 6--1024x1024.webp
  ['1jJnXocTRO3AoUI5f6TGbmmpxDs0khE48', CPX_BR, '4.'],            // Planilha UTM - CPX.xlsx
  ['1-yQ3iUVDr3pHw8mAeEmAPOsv3dHEEVxX', CPX_BR, '11.'],           // Formulário de Matrícula CPX (respostas).xlsx
  ['19sjQ2cjon16r6GekPbOek45OkZbvsreV', CPX_BR, '1.'],            // Módulo de encerramento.docx
  ['1E27x2nQqw-gnuZedMXb2KPMjcSikUMy-', CPX_BR, '1.'],            // Curso de Preenchimento Express.docx
];

function subpasta(paiId, prefixo) {
  const it = DriveApp.getFolderById(paiId).getFolders();
  while (it.hasNext()) {
    const f = it.next();
    if (f.getName().trim().startsWith(prefixo + ' ')) return f;
  }
  return null;
}

function organizarCPX() {
  MOVER.forEach(([id, pai, prefixo]) => {
    try {
      const arq = DriveApp.getFileById(id);
      const destino = subpasta(pai, prefixo);
      if (!destino) { Logger.log('SEM PASTA ' + prefixo + ' para: ' + arq.getName()); return; }
      arq.moveTo(destino);
      Logger.log('OK  ' + arq.getName() + '  →  ' + destino.getName());
    } catch (e) {
      Logger.log('ERRO ' + id + ': ' + e.message);
    }
  });
  // Renomear a pasta CPX para CPX Brasil (padrão Brasil x Latam)
  const br = DriveApp.getFolderById(CPX_BR);
  if (br.getName() === 'CPX') { br.setName('CPX Brasil'); Logger.log('OK  pasta renomeada para CPX Brasil'); }
}
