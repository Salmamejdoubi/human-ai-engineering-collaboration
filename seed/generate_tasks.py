from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from IPython.display import display
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, HistGradientBoostingClassifier
from sklearn.metrics import average_precision_score, roc_auc_score, precision_recall_curve, precision_score, recall_score, brier_score_loss

rng = np.random.default_rng(42)
ROOT = Path('.')
OUT = ROOT / 'results'; OUT.mkdir(exist_ok=True)
plt.rcParams.update({'figure.figsize': (8.5, 4.5), 'figure.dpi': 130, 'axes.spines.top': False, 'axes.spines.right': False, 'axes.grid': True, 'grid.alpha': .2})
colours = plt.colormaps['cubehelix'](np.linspace(.18,.79,6))


demand = pd.read_csv(ROOT/'data/demand.csv')
attendance = pd.read_csv(ROOT/'data/attendance.csv')
team = pd.read_csv(ROOT/'data/team.csv')
skills = pd.read_csv(ROOT/'data/skills.csv').set_index('engineer')
weeks = sorted(demand.week.unique())
week_map = {w:i+1 for i,w in enumerate(weeks)}
streams = sorted(demand.stream.unique())
assert len(weeks)==52 and len(streams)==6 and len(team)==20
nominal = team.groupby('home_stream').size()*35.2
capacity = attendance.groupby(['week','stream']).available_hours.sum()
records = []; task_id = 0
for stream in streams:
    pending = []
    home = team.loc[team.home_stream.eq(stream),'engineer']
    coverage = int((skills.loc[home,stream]>=2).sum())
    for week in weeks:
        w = week_map[week]; start = (w-1)*5
        row = demand.loc[demand.week.eq(week)&demand.stream.eq(stream)].iloc[0]
        count = int(row.incoming_tasks)
        raw = rng.lognormal(0,.45,count)
        expected = raw/raw.sum()*row.incoming_hours if count else raw
        # Measurable opening work: nominal effort less work already logged, floored at zero.
        opening = sum(max(0,t['estimated_hours']-t['worked']) for t in pending)
        opening_count = len(pending)
        previous_capacity = float(capacity.loc[(weeks[w-2],stream)]) if w>1 else float(nominal[stream])
        batch = []
        for effort in expected:
            task_id += 1
            priority = int(rng.choice([0,1,2],p=[.15,.55,.30]))
            sla = [2,5,10][priority]
            factor = float(rng.lognormal(-.5*.35**2,.35))
            t = dict(task_id=task_id,stream=stream,week=w,release_day=start,due_day=start+sla-1,
                     priority=priority,sla_days=sla,estimated_hours=float(effort),opening_hours=opening,
                     opening_tasks=opening_count,batch_hours=float(row.incoming_hours),batch_tasks=count,
                     nominal_capacity=float(nominal[stream]),previous_capacity=previous_capacity,
                     autonomous_home_staff=coverage,actual_effort=float(effort*factor),worked=0.,completion_day=np.nan)
            batch.append(t); records.append(t)
        pending.extend(batch)
        # Operational queue estimate available at release; no realised future work or attendance.
        queued_effort = 0.
        for t in sorted(pending,key=lambda t:(t['priority'],t['due_day'],t['task_id'])):
            queued_effort += max(0,t['estimated_hours']-t['worked'])
            if t['release_day']==start:
                t['queue_effort_ahead_inclusive'] = queued_effort
        for day in range(start,start+5):
            remaining_capacity = float(capacity.loc[(week,stream)])/5
            pending.sort(key=lambda t:(t['priority'],t['due_day'],t['task_id']))
            for t in pending:
                served = min(remaining_capacity,t['actual_effort']-t['worked'])
                t['worked'] += served; remaining_capacity -= served
                if t['actual_effort']-t['worked']<1e-8: t['completion_day']=day
                if remaining_capacity<1e-8: break
            pending = [t for t in pending if pd.isna(t['completion_day'])]

tasks = pd.DataFrame(records)
tasks['matured'] = tasks.due_day.lt(260)
tasks['late'] = np.where(tasks.matured, (tasks.completion_day.isna()|tasks.completion_day.gt(tasks.due_day)).astype(int), np.nan)
tasks['pressure'] = (tasks.opening_hours+tasks.batch_hours)/tasks.nominal_capacity
assert len(tasks)==demand.incoming_tasks.sum()
assert np.allclose(tasks.groupby(['week','stream']).estimated_hours.sum().sort_index(), demand.assign(week=demand.week.map(week_map)).set_index(['week','stream']).incoming_hours.sort_index())
assert tasks.loc[tasks.completion_day.notna(),'completion_day'].ge(tasks.loc[tasks.completion_day.notna(),'release_day']).all()
tasks.to_csv(OUT/'synthetic_tasks.csv',index=False)
print(f'{len(tasks):,} tasks; {tasks.matured.sum():,} matured deadlines; {tasks.late.mean():.1%} late among matured.')

