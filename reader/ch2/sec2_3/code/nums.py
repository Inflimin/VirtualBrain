import numpy as np
W=np.array([0,1.02,-0.257,-0.048,-0.332]); F=np.array([0,0.397,1.02,0.328,-0.257,-0.658,-0.048,-0.248,-0.332])
avg=(W[:-1]+W[1:])/2
print("averages",avg); print("shifts",F[1::2]-avg); print("shift/0.25",(F[1::2]-avg)/0.25)
print(0.5*np.sqrt(0.25), 0.3*0.25, 0.7*0.25, 0.25/4, 0.25/2, 3*0.25/2)
