# A tile of dark fine-grained granite (gabbro): feldspar laths, pyroxene, a few bright grains. 20 cm across, wraps on every side.
import numpy as np
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter
from PIL import Image
N=1536; g=np.random.default_rng(5); yy,xx=np.mgrid[0:N,0:N]/N
def cells(n,stretch=1.0,ang=None):
    p=g.random((n,2)); q=np.concatenate([p+[i,j] for i in(-1,0,1) for j in(-1,0,1)]); idx=np.tile(np.arange(n),9)
    w=gaussian_filter(g.standard_normal((N,N)),6,mode='wrap'); w/=w.std(); w2=gaussian_filter(g.standard_normal((N,N)),6,mode='wrap'); w2/=w2.std()
    d,i=cKDTree(q).query(np.stack([yy+w*.0018,xx+w2*.0018],-1).reshape(-1,2),k=2); return idx[i[:,0]].reshape(N,N),(d[:,1]-d[:,0]).reshape(N,N)
base=np.full((N,N),.20)
i,e=cells(26000); t=g.random(26000); v=np.where(t<.52,g.normal(.15,.03,26000),np.where(t<.93,g.normal(.27,.05,26000),g.normal(.46,.09,26000))); a=v[i]
i2,e2=cells(90000); v2=g.normal(0,.035,90000); a=a+v2[i2]
a+=gaussian_filter(g.standard_normal((N,N)),1,mode='wrap')*.03; a+=gaussian_filter(g.standard_normal((N,N)),60,mode='wrap')*1.2
a=np.clip(a,.04,.8); tint=np.stack([a*.985,a*1.0,a*1.025],-1)
Image.fromarray((np.clip(tint,0,1)*255).astype('uint8')).save('granite.webp',quality=82,method=6)
