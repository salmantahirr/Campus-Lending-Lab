"""Illustrative funnel only."""
import csv
with open('funnel.csv','w') as f:
 w=csv.writer(f);w.writerow(['week','views','reservations','pickups','on_time'])
 for i,(v,r,p,t) in enumerate([(120,30,21,19),(150,45,36,30),(180,54,45,40),(200,70,56,51)],1):
    assert 0<=t<=p<=r<=v
    w.writerow([i,v,r,p,t])
    print(i,round(100*r/v,1),round(100*p/r,1),round(100*t/p,1))
