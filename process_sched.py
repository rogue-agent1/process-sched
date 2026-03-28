#!/usr/bin/env python3
"""process_sched - CPU scheduler simulation."""
import sys
class Process:
    def __init__(self, name, arrival, burst, priority=0):
        self.name=name; self.arrival=arrival; self.burst=burst; self.priority=priority
        self.remaining=burst; self.start=-1; self.finish=-1; self.wait=0
def fcfs(processes):
    procs=sorted(processes, key=lambda p:p.arrival); time=0; timeline=[]
    for p in procs:
        if time<p.arrival: time=p.arrival
        p.start=time; p.finish=time+p.burst; p.wait=p.start-p.arrival
        timeline.append((p.name,p.start,p.finish)); time=p.finish
    return timeline, procs
def sjf(processes):
    procs=[Process(p.name,p.arrival,p.burst,p.priority) for p in processes]
    time=0; done=[]; ready=[]; timeline=[]
    remaining=list(procs)
    while remaining or ready:
        ready.extend([p for p in remaining if p.arrival<=time]); remaining=[p for p in remaining if p.arrival>time]
        if not ready:
            if remaining: time=min(p.arrival for p in remaining); continue
            else: break
        ready.sort(key=lambda p:p.burst); p=ready.pop(0)
        p.start=time; p.finish=time+p.burst; p.wait=p.start-p.arrival
        timeline.append((p.name,p.start,p.finish)); time=p.finish; done.append(p)
    return timeline, done
def round_robin(processes, quantum=2):
    procs=[Process(p.name,p.arrival,p.burst,p.priority) for p in processes]
    time=0; queue=[]; timeline=[]; remaining=sorted(procs,key=lambda p:p.arrival)
    while remaining or queue:
        queue.extend([p for p in remaining if p.arrival<=time]); remaining=[p for p in remaining if p.arrival>time]
        if not queue:
            if remaining: time=remaining[0].arrival; continue
            else: break
        p=queue.pop(0)
        if p.start<0: p.start=time
        run=min(quantum, p.remaining)
        timeline.append((p.name,time,time+run)); time+=run; p.remaining-=run
        queue.extend([pr for pr in remaining if pr.arrival<=time]); remaining=[pr for pr in remaining if pr.arrival>time]
        if p.remaining>0: queue.append(p)
        else: p.finish=time; p.wait=p.finish-p.arrival-p.burst
    return timeline, procs
def display(name, timeline, procs):
    print(f"\n{name}:")
    print("Timeline:", " ".join(f"[{n}:{s}-{e}]" for n,s,e in timeline))
    total_wait=sum(p.wait for p in procs); total_turn=sum(p.finish-p.arrival for p in procs)
    print(f"Avg wait: {total_wait/len(procs):.1f}, Avg turnaround: {total_turn/len(procs):.1f}")
if __name__=="__main__":
    procs=[Process("P1",0,6),Process("P2",1,4),Process("P3",2,2),Process("P4",3,3)]
    for name,fn in [("FCFS",fcfs),("SJF",sjf)]:
        t,p=fn(procs); display(name,t,p)
    t,p=round_robin(procs,quantum=2); display("Round Robin (q=2)",t,p)
