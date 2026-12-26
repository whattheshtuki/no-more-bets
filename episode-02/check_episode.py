"""Verify episode two offline using Python 3.10+ and the standard library."""
from pathlib import Path
from hashlib import sha256
from statistics import median
from collections import Counter
from subprocess import run
import csv, json, sys

ROOT = Path(__file__).resolve().parent
FIRST, SECOND, FRESH = (ROOT / p for p in ('01-cammegh', '02-klaus', '03-fresh'))
WHEEL = [0,32,15,19,4,21,2,25,17,34,6,27,13,36,11,30,8,23,10,5,24,16,33,1,20,14,31,9,22,18,29,7,28,12,35,3,26]


def read(f):
    return json.loads(f.read_bytes())


def table(f):
    with f.open(encoding='utf-8-sig', newline='') as src:
        rows = list(csv.DictReader(src))
    index = {int(x['spin']): x for x in rows}
    assert len(index) == len(rows), f
    return index


def checked(f, digest):
    assert sha256(f.read_bytes()).hexdigest() == digest, f


def verify_files():
    checks = (ROOT/'SHA256SUMS').read_text(encoding='utf8').splitlines()
    for line in checks:
        digest, name = line.split('  ', 1)
        checked(ROOT / name, digest)
    print('Release hashes verified for', len(checks), 'files.')
    # Check the original experiment hashes separately from the release inventory.
    for folder, record in [(FIRST/'pass1', 'frozen'), (FIRST/'pass2', 'locked')]:
        for name, digest in read(folder/'analysis'/(record+'.json')).items():
            checked(folder/name, digest)
    for j in (1, 2):
        folder = SECOND / f'pass{j}'
        for name, digest in read(folder/'analysis/before.json').items():
            checked(folder/name, digest)
    for name, digest in read(SECOND/'predictions-lock.json')['files'].items():
        checked(SECOND/name.removeprefix('work/klaus/'), digest)
    stages = [read(SECOND / (s+'.json'))['created'] for s in ('lock','input-lock','predictions-lock')]
    assert stages == sorted(set(stages))


def band(i):
    return [WHEEL[(i+j) % 37] for j in range(-4, 5)]


def calls(which):
    """Match every anonymous response to a motion row. No outcome is used here."""
    first = which == FIRST
    rows = table(which / ('Trigger-audit.csv' if first else 'Motion.csv'))
    fields = ('direction ball_deg zero_deg signed_fraction speed rotor slowing' if first
              else 'd ball_deg zero_deg frac ball_speed rotor_speed slow').split()
    lookup = read(which/'pass1/analysis/key.json')
    assert lookup == read(which/'pass2/analysis/key.json')
    mapping = {(q['batch'], q['case']): q for q in lookup}
    expected = {i for i, r in rows.items() if r['call']}
    assert len(lookup) == len(mapping) == len(expected)
    answers = {}
    for j in (1, 2):
        origin = which / f'pass{j}'
        found = {}
        for batch in sorted({k[0] for k in mapping}):
            text = (origin/'requests'/batch/'forecast.txt').read_text(encoding='utf8')
            training, test = text.split('\nTraining\n')[1].split('\nTest\n')
            assert len(training.strip().splitlines()) == 4
            head, *data = test.split('\n\n')[0].splitlines()
            assert head == 'case,dir,ball_deg,zero_deg,frac,ball_speed,rotor_speed,slow'
            replies = read(origin/'answers'/(batch+'.json'))['calls']
            by_case = {r['case']:r for r in replies}
            assert len(data) == len(replies) == len(by_case)
            for row in csv.reader(data):
                case = int(row[0])
                q = mapping[batch, case]
                i = q['spin']
                motion = rows[i]
                assert i not in found and i > 24
                assert float(motion[fields[4]]) <= .55 and motion['prefix'] == 'pass'
                assert int(motion['base']) == q['base'] and int(motion[fields[0]]) == q['d']
                assert [float(motion[x]) for x in fields] == list(map(float, row[1:])), (i, batch)
                found[i] = by_case[case]
        assert found.keys() == expected
        answers[j] = found
    for q in sorted(lookup, key=lambda q:q['spin']):
        i, d = q['spin'], q['d']
        first_reply, extra = answers[1][i], answers[2][i]
        line = (q['base'] + d*first_reply['M']) % 37
        picks = [band(line+d*m) for m in (17, first_reply['B'], extra['B'])]
        yield i, WHEEL[line], extra, picks


def first_wheel():
    records = table(FIRST/'All-spins.csv')
    outcomes = table(FIRST/'pass1/analysis/adjudicated.csv')
    observed = table(FIRST/'Crossings/crossings.csv')
    local = table(FIRST/'Local-projection.csv')
    detail = table(FIRST/'Calls.csv')
    metrics = Counter()
    totals = [0, 0, 0]
    times, baseline, speeds = [], [], []
    assert len(records) == 1000 and len(detail) == 974
    for i, line, extra, picks in calls(FIRST):
        r, c, actual = records[i], detail[i], observed[i]
        win = int(outcomes[i]['outcome'])
        hits = [int(win in sector) for sector in picks]
        assert win == int(r['winner']) == int(c['winner'])
        assert r['status'] == 'scored'
        assert hits == [int(c[x]) for x in ('fixed17_hit','original_hit','new_hit')]
        assert sorted(picks[0]) == sorted(map(int, r['nine_pockets'].split()))
        assert picks[2][4] == int(c['new_center']) and line == int(c['original_crossing'])
        assert extra['cs']/100 == float(c['pred_s']) and extra['A'] == int(c['pred_angle'])
        totals = [t+h for t,h in zip(totals, hits)]
        metrics['all'] += 1
        assert c['quality'] == actual['confidence']
        if actual['confidence'] != 'high':
            continue
        pocket = int(actual['pocket'])
        elapsed = float(actual['elapsed'])
        times.append(abs(extra['cs']/100 - elapsed))
        baseline.append(abs(5.8 - elapsed))
        speeds.append((float(c['speed_deg_per_s'])+float(c['rotor_deg_per_s']))*37/3600)
        metrics['exact'] += line == pocket
        half = 'early' if i <= 512 else 'late'
        metrics[half] += 1
        metrics[half+'9'] += pocket in band(WHEEL.index(line))
        def nearest(angle):
            return min([356,44,92,137,180,222,264,308], key=lambda x:abs((angle-x+180)%360-180))
        if nearest(extra['A']) == nearest(float(actual['cross_angle'])):
            metrics['matched'] += 1
            metrics['simple'] += hits[1]
            metrics['extra'] += hits[2]
        if i > 500:
            metrics['later'] += 1
            for x in ('pocket', 'if_known_time_pocket'):
                metrics[x] += pocket in band(WHEEL.index(int(local[i][x])))
        if i == 77:
            assert (line, pocket, extra['cs'], round(elapsed,2), picks[0][4], win) == (6,6,613,7.20,29,2)
    assert totals == [234,247,264] and metrics['all'] == 974
    assert len(times) == 617 and metrics['exact'] == 15
    assert (metrics['early'],metrics['early9'],metrics['late'],metrics['late9']) == (312,117,305,77)
    assert [sum(t <= .100000001 for t in a) for a in (times,baseline)] == [84,92]
    assert [metrics[k] for k in ('later','pocket','if_known_time_pocket')] == [312,109,309]
    assert [metrics[k] for k in ('matched','simple','extra')] == [110,30,30]
    print('617 clear crossings. Timing within 0.10 s: 84 vs 92. Median absolute errors:',
          round(median(times),3), round(median(baseline),3), 's.')
    print('Median relative travel in 0.10 s:',round(median(speeds),2),'pockets.')
    print('Exact: 15. Within four: 194 (117/312 then 77/305). Local fit: 109 vs 309 with hindsight.')
    print('Same nearest diamond: 110, with 30 hits for each rule.')
    print('First recording:',totals,'hits in 974. Net chips:',[36*h-9*974 for h in totals])


def second_wheel():
    ledger = table(SECOND/'Calls.csv')
    locked = table(SECOND/'predictions.csv')
    tally = [0]
    assert len(ledger) == 276 and set(ledger)-set(locked) == {200}
    for i, _, _, picks in calls(SECOND):
        r = ledger[i]
        win = int(r['winning_pocket'])
        assert list(map(int,locked[i]['primary'].split())) == picks[2] == list(map(int,r['primary_sector'].split()))
        hit = int(win in picks[2])
        assert hit == int(r['primary'])
        tally.append(tally[-1]+36*hit-9)
        if i==300:
            assert (win,hit,picks[2][4]) == (20,1,31)
    assert len(tally) == 276 and (tally[123],tally[265],tally[-1]) == (-135,-9,81)
    assert (tally[-1]+275*9)//36 == 71 and tally[-1]-3*36 == -27
    print('Second recording: 71/275. Net +81. Three fewer wins would mean -27.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable Python assertions before running this check.')
    verify_files()
    first_wheel()
    second_wheel()
    print('Fresh replication follows.', flush=True)
    run([sys.executable, '-B', str(FRESH/'reproduce.py')], check=True)
    print('Episode 2 checks passed.')
