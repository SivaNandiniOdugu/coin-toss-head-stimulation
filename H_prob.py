import random
import matplotlib.pyplot as P
toss=['H','T']
H_count=0
series=[]
for i in range(1,10001):
  outcomes=(random.choice(toss))
  if outcomes=='H':
    H_count+=1
    series.append(H_count/i)

print(series)

P.plot(series)
P.xlabel("Number of flips")
P.ylabel("proportion of Heads")
P.title("coin flip simulation")
P.show()



