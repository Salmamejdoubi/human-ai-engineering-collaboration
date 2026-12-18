import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
rng = np.random.default_rng(42)
OUT = Path('data'); OUT.mkdir(exist_ok=True)
# Public synthetic workstream labels; no employee identities or measured workload.
streams = ['TCAP programmes','Methods and operations','Data quality','Service quality','Fibre design','Transmission preparation']
headcount = [4,3,2,2,2,7]
# Illustrative workload mix: 12 tasks per engineer per week, before seasonality.
mean_arrivals = [12*n for n in headcount]
effort = [3,3,2,3,4,3]
assert sum(headcount)==20 and len(streams)==6
weeks = pd.date_range('2024-01-01', periods=52, freq='W-MON') # synthetic calendar, not experiment date

from matplotlib import colormaps
from cycler import cycler
plt.rcParams['axes.prop_cycle'] = cycler(color=colormaps['cubehelix'](np.linspace(.18,.75,6)))
plt.rcParams.update({'axes.spines.top':False,'axes.spines.right':False,'axes.grid':True,'grid.alpha':.18})

staff=[]
for stream,count in zip(streams,headcount):
    for _ in range(count):
        staff.append({'engineer':f'E{len(staff)+1:02d}','home_stream':stream})
team=pd.DataFrame(staff)
skills=pd.DataFrame(0,index=team.engineer,columns=streams)
for row in team.itertuples():
    skills.loc[row.engineer,row.home_stream]=2
    secondary=rng.choice([s for s in streams if s!=row.home_stream],2,replace=False)
    skills.loc[row.engineer,secondary]=[2,1]
team.to_csv(OUT/'team.csv',index=False); skills.to_csv(OUT/'skills.csv')
print('Eligible engineers per stream:'); print((skills>=2).sum())


attendance=[]; demand=[]
for i,week in enumerate(weeks):
    for row in team.itertuples():
        absent=int(rng.choice([0,1,2,5],p=[.84,.09,.04,.03]))
        attendance.append((week,row.engineer,row.home_stream,absent,40*.85*(5-absent)/5))
    for j,stream in enumerate(streams):
        seasonal=1+.15*np.sin(2*np.pi*i/26+j)
        surge=1.4 if 22<=i<=25 and j in [0,3,4] else 1
        count=rng.poisson(mean_arrivals[j]*seasonal*surge)
        demand.append((week,stream,count,effort[j],count*effort[j]))
attendance=pd.DataFrame(attendance,columns=['week','engineer','stream','absent_days','available_hours'])
demand=pd.DataFrame(demand,columns=['week','stream','incoming_tasks','hours_per_task','incoming_hours'])
attendance.to_csv(OUT/'attendance.csv',index=False); demand.to_csv(OUT/'demand.csv',index=False)
assert len(attendance)==1040 and len(demand)==312
assert attendance.available_hours.between(0,34.0+1e-9).all()


capacity=attendance.groupby(['week','stream'],as_index=False).available_hours.sum()
base=demand.merge(capacity,on=['week','stream'],validate='one_to_one').sort_values(['stream','week'])
rows=[]
for stream,group in base.groupby('stream'):
    backlog=0.
    for r in group.itertuples():
        available=backlog+r.incoming_hours
        completed=min(available,r.available_hours)
        end=available-completed
        rows.append(dict(week=r.week,stream=stream,opening_hours=backlog,incoming_hours=r.incoming_hours,available_hours=r.available_hours,processed_hours=completed,backlog_hours=end,idle_hours=r.available_hours-completed))
        backlog=end
result=pd.DataFrame(rows)
assert np.allclose(result.opening_hours+result.incoming_hours-result.processed_hours,result.backlog_hours)
assert (result.processed_hours<=result.available_hours+1e-9).all()
result.to_csv(OUT/'fixed_allocation.csv',index=False)
summary=result.groupby('stream').agg(incoming_hours=('incoming_hours','sum'),processed_hours=('processed_hours','sum'),idle_hours=('idle_hours','sum'),final_backlog_hours=('backlog_hours','last')).round(1)
print(summary.to_string())
print('Totals:',summary.sum().to_dict())

