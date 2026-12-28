"""Testes de comportamento em copias temporarias; sem AD, Entra ou credenciais.

python iam-corporativo/automacao/tests/test_public_examples.py --powershell powershell.exe
python iam-corporativo/automacao/tests/test_public_examples.py --powershell pwsh
"""
import argparse
import csv
import json
from pathlib import Path
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[2]
PUBLIC = ROOT / 'evidencias/sanitizadas/IAM-010/conferencia-final-ad'


def read_csv(path):
    with path.open(encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream))


def write_csv(path, rows, fields):
    with path.open('w', encoding='utf-8-sig', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--powershell', default='powershell.exe')
    parser.add_argument('--temp-root', help='Pasta gravavel para os testes; padrao: temporarios do sistema')
    args = parser.parse_args()
    engine = shutil.which(args.powershell)
    if not engine:
        raise RuntimeError('PowerShell nao encontrado: ' + args.powershell)
    passed = []
    temp_root = Path(args.temp_root or tempfile.gettempdir()).resolve()
    temp_root.mkdir(parents=True, exist_ok=True)
    temporary = tempfile.TemporaryDirectory(prefix='iam-public-tests-', dir=temp_root)
    work = Path(temporary.name).resolve()
    # Only the generated directory under the selected temp root is cleaned up.
    work.relative_to(temp_root)
    try:
        def run(name, script, parameters=(), success=True):
            result = subprocess.run([engine, '-NoProfile', '-NonInteractive', '-ExecutionPolicy', 'Bypass',
                                     '-File', str(script), *map(str, parameters)], cwd=ROOT, capture_output=True)
            if (result.returncode == 0) != success:
                detail = (result.stdout + result.stderr).decode('utf-8', errors='replace')
                raise AssertionError(f'{name}: codigo {result.returncode}\n{detail}')
            return result

        simple = ROOT/'automacao/Invoke-IamReconciliation.ps1'
        output = work/'excecoes.csv'
        run('reconciliacao valida', simple, ['-Saida', output])
        expected = {(r['Associacao'], r['Acao']) for r in read_csv(ROOT/'automacao/excecoes.csv')}
        assert {(r['Associacao'], r['Acao']) for r in read_csv(output)} == expected
        passed.append('reconciliacao: tres excecoes originais')
        invalids = {
            'colunas erradas': 'nome,acessos\nAna,GG_FIN_READ\n',
            'sem linhas': 'conta,grupos\n',
            'conta vazia': 'conta,grupos\n,GG_FIN_READ\n',
            'grupo vazio': 'conta,grupos\nAna,\n',
            'conta duplicada': 'conta,grupos\nAna,GG_FIN_READ\nAna,GG_SUP_READ\n',
            'associacao duplicada': 'conta,grupos\nAna,GG_FIN_READ|GG_FIN_READ\n',
        }
        previous = output.read_bytes()
        for name, content in invalids.items():
            source = work/(name.replace(' ', '-')+'.csv')
            source.write_text(content, encoding='utf-8-sig')
            run(name, simple, ['-Entrada', source, '-Saida', output], success=False)
            assert output.read_bytes() == previous, 'Falha de entrada alterou o resultado anterior'
            passed.append('rejeita: '+name)
        run('arquivo ausente', simple, ['-Entrada', work/'ausente.csv', '-Saida', output], success=False)
        assert output.read_bytes() == previous
        passed.append('rejeita arquivo ausente e preserva saida anterior')
        clean = work/'sem-excecoes.csv'
        clean.write_text('conta,grupos\nusr_ana.silva,GG_FIN_READ|GG_VPN_USERS\nsvc_iam_report,GG_FIN_READ\n', encoding='utf-8-sig')
        run('zero excecoes', simple, ['-Entrada', clean, '-Saida', output])
        assert read_csv(output) == [] and 'Associacao' in output.read_text(encoding='utf-8-sig')
        passed.append('zero excecoes mantem cabecalho')

        for stage in ('Antes', 'Depois'):
            run('SoD '+stage, ROOT/'automacao/SoD-001/Invoke-SoDCase.ps1',
                ['-Etapa', stage, '-PastaSaida', work/'sod'])
            generated = json.loads((work/'sod'/(stage.lower()+'.json')).read_text(encoding='utf-8-sig'))
            original = json.loads((ROOT/'evidencias/sanitizadas/IAM-010/sod-demonstracao'/(stage.lower()+'.json')).read_text(encoding='utf-8-sig'))
            assert generated == original, 'Resultado SoD mudou'
            passed.append('SoD '+stage+': comando sem PastaEntrada e resultado preservado')

        compare = ROOT/'automacao/Compare-FinalAdGroups.ps1'
        result_dir = work/'grupos-default'
        run('grupos original', compare, ['-PastaSaida', result_dir])
        summary = json.loads((result_dir/'resumo.json').read_text(encoding='utf-8-sig'))
        assert (summary['AssociacoesConformes'],summary['AssociacoesAusentes'],summary['AssociacoesExcedentes'],summary['Divergencias']) == (8,0,0,0)
        assert len(read_csv(result_dir/'comparacao.csv')) == 35
        passed.append('coleta original: oito associacoes e 35 verificacoes conformes')

        for change in ('ausente', 'excedente', 'duplicada', 'referencia invalida', 'grupo vazio removido', 'todos membros removidos'):
            folder = work/change.replace(' ', '-')
            folder.mkdir()
            for name in ('usuarios-ad.csv','grupos-ad.csv','associacoes-ad.csv','grupos-esperados.csv'):
                shutil.copy2(PUBLIC/name, folder/name)
            links = read_csv(folder/'associacoes-ad.csv')
            groups = read_csv(folder/'grupos-ad.csv')
            if change == 'ausente':
                links = [r for r in links if not (r['Grupo']=='GG_FIN_READ' and r['Membro']=='EMP0006')]
            elif change == 'excedente':
                links.append({'Grupo':'GG_FIN_READ','Membro':'EMP0002','TipoMembro':'user'})
            elif change == 'duplicada':
                links.append(links[0].copy())
            elif change == 'referencia invalida':
                links[0]['Membro'] = 'GRUPO-INEXISTENTE'
            elif change == 'grupo vazio removido':
                groups = [r for r in groups if r['Grupo'] != 'DL_FIN_SAIDA_WRITE']
            else:
                links = []
            for group in groups:
                group['MembrosDiretos'] = str(sum(r['Grupo']==group['Grupo'] for r in links))
            write_csv(folder/'associacoes-ad.csv', links, ['Grupo','Membro','TipoMembro'])
            write_csv(folder/'grupos-ad.csv', groups, ['Grupo','Escopo','Categoria','MembrosDiretos'])
            run('grupos '+change, compare, ['-PastaEntrada', folder, '-PastaSaida', folder/'saida'], success=False)
            if change in ('duplicada', 'referencia invalida'):
                assert not (folder/'saida/resumo.json').exists(), 'Entrada inconsistente produziu resumo'
            else:
                s = json.loads((folder/'saida/resumo.json').read_text(encoding='utf-8-sig'))
                assert s['Divergencias'] > 0
                if change == 'ausente': assert s['AssociacoesAusentes'] == 1
                if change == 'excedente': assert s['AssociacoesExcedentes'] == 1
                if change == 'todos membros removidos': assert s['AssociacoesAusentes'] == 8
            passed.append('grupos: detecta '+change)
        print(json.dumps({'engine':engine, 'passed':len(passed), 'checks':passed}, ensure_ascii=False, indent=2))
    finally:
        temporary.cleanup()


if __name__ == '__main__':
    main()
