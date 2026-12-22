import random,json
random.seed(5521)
MK=["ETH","NEAR","WLD","ZEC","SOL","ADA"]
bal=100.0;tr=[]
for i in range(88):
    m=random.choice(MK);side=random.choice(["LONG","SHORT"])
    win=random.random()<0.84
    r=random.uniform(0.03,0.075) if win else -random.uniform(0.015,0.035)
    p=round(bal*r,2);bal=round(bal+p,2);tr.append([m,side,p,bal])
w=sum(t[2]>0 for t in tr)
print("final",bal,"trades",len(tr),"wins",w,"losses",len(tr)-w,"best",max(t[2] for t in tr),"worst",min(t[2] for t in tr))
json.dump(tr,open('sim_trades.json','w'))
