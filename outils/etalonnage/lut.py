import sys
# carte de dégradé sur la luminance : couleurs de la marque uniquement
def hx(h): return [int(h[i:i+2],16)/255 for i in (0,2,4)]
STOPS={'profond':[(0,'1E1B4B'),(0.35,'4F46E5'),(0.68,'A98BF2'),(0.9,'F5F3FF'),(1,'FFFFFF')],'pastel':[(0,'4F46E5'),(0.45,'A98BF2'),(0.8,'EEF2FF'),(1,'FFFFFF')],'eclaircie':[(0,'1E1B4B'),(0.30,'4F46E5'),(0.62,'A98BF2'),(0.86,'F5F3FF'),(1,'FFFFFF')]}
def mapc(l,stops,gamma):
    import math
    e=LO; l=(math.log(max(0,l)+e)-math.log(e))/(math.log(1+e)-math.log(e)); l=max(0,min(1,l))**gamma
    for (a,ca),(b,cb) in zip(stops,stops[1:]):
        if l<=b:
            t=(l-a)/(b-a) if b>a else 0; A,B=hx(ca),hx(cb); return [A[i]+(B[i]-A[i])*t for i in range(3)]
    return hx(stops[-1][1])
name,gamma,N=sys.argv[1],float(sys.argv[2]),33
LO,HI=float(sys.argv[3]),float(sys.argv[4])
st=STOPS[name]
out=[f'LUT_3D_SIZE {N}']
for b in range(N):
  for g in range(N):
    for r in range(N):
      R,G,B=r/(N-1),g/(N-1),b/(N-1)
      pass
lines=[f'TITLE "{name}"',f'LUT_3D_SIZE {N}']
for b in range(N):
  for g in range(N):
    for r in range(N):
      R,G,B=r/(N-1),g/(N-1),b/(N-1); l=0.2126*R+0.7152*G+0.0722*B
      c=mapc(l,st,gamma); lines.append(' '.join(f'{v:.5f}' for v in c))
open(sys.argv[5],'w').write('\n'.join(lines))
