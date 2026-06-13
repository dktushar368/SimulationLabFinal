class Activity:
    def __init__ (self, duration, preds):
        self.duration = duration
        self.preds = preds
        self.succs = []
        self.es=self.ef=self.ls=self.lf=self.st=0
        
activities = {}

with open("precedence-relationship.txt") as f:
    for line in f:
        parts=line.strip().split()
        name, dur=parts[0], int(parts[1])
        preds = parts[2].split(',') if len(parts)>2 else []
        
        activities[name]=Activity(dur, preds)
        
for name, act in activities.items():
    for p in act.preds:
        activities[p].succs.append(name)
        
names = list(activities.keys())

for name in names:
    act = activities[name]
    
    act.es = max ([activities[p].ef for p in act.preds], default=0)
    act.ef = act.es  + act.duration

max_ef = max([act.ef for act in activities.values()])

for name in reversed(names):
    act = activities[name]
    
    act.lf=min([activities[s].ls for s in act.succs], default=max_ef)
    act.ls = act.lf - act.duration
    act.st = act.ls - act.es
    
print(f"{'Activity':<10}{'ES':>4} {'EF':>4} {'LS':>4} {'LF':>4} {'ST':>4}")
print("-" * 40)

critical_path = []
for name , act in activities.items():
    print(f"{name:<10} {act.es:>4} {act.ef:>4} {act.ls:>4} {act.lf:>4} {act.st:>4}")
    if act.st==0:
        critical_path.append(name)
        
print("-"*40)
print(f"Project Duration: {max_ef}")
print(f"Critical path: {critical_path}")