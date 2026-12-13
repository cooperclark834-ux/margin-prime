import numpy as np, sys, json
sr=22050
def load(f):
    a=np.frombuffer(open(f,'rb').read(),np.int16).reshape(-1,2).astype(np.float32)/32768
    return a
def stft_mag(x,n=1024,h=256):
    w=np.hanning(n); fr=1+(len(x)-n)//h
    idx=np.arange(n)[None,:]+h*np.arange(fr)[:,None]
    return np.abs(np.fft.rfft(x[idx]*w,axis=1))
out={}
for f in sys.argv[1:]:
    a=load(f); mid=(a[:,0]+a[:,1])/2; side=(a[:,0]-a[:,1])/2
    S=stft_mag(mid); freqs=np.fft.rfftfreq(1024,1/sr)
    logS=np.log1p(100*S); flux=np.maximum(0,np.diff(logS,axis=0)).sum(1)
    flux=flux-np.convolve(flux,np.ones(32)/32,'same'); flux=np.maximum(flux,0)
    fps=sr/256
    ac=np.correlate(flux,flux,'full')[len(flux)-1:]
    lags=np.arange(len(ac)); bpm=60*fps/np.maximum(lags,1)
    sel=(bpm>70)&(bpm<180); best=lags[sel][np.argmax(ac[sel])]; tempo=60*fps/best
    # top 3 candidates
    order=np.argsort(ac[sel])[::-1]; cands=[]
    for i in order:
        b=round(float(bpm[sel][i]),1)
        if all(abs(b-c)>3 for c in cands): cands.append(b)
        if len(cands)==3: break
    rms=lambda x: 20*np.log10(np.sqrt(np.mean(x**2))+1e-9)
    # per-second RMS
    sec=[round(rms(mid[i*sr:(i+1)*sr]),1) for i in range(len(mid)//sr)]
    cent=(S*freqs).sum(1)/(S.sum(1)+1e-9)
    # band energy share
    def band(lo,hi): m=(freqs>=lo)&(freqs<hi); return float((S[:,m]**2).sum())
    tot=band(0,11025)
    bands={k:round(100*band(*v)/tot,1) for k,v in {'sub<60':(0,60),'low60-250':(60,250),'mid250-2k':(250,2000),'hi2k-6k':(2000,6000),'air>6k':(6000,11025)}.items()}
    # dominant sustained freq
    meanS=S.mean(0); pk=freqs[np.argmax(meanS[20:])+20]
    out[f]={'duration_s':round(len(mid)/sr,2),'mid_rms_db':round(rms(mid),1),'side_rms_db':round(rms(side),1),
     'side_minus_mid_db':round(rms(side)-rms(mid),1),'tempo_candidates_bpm':cands,'centroid_hz_mean':int(cent.mean()),
     'band_energy_pct':bands,'dominant_spectral_peak_hz':round(float(pk),1),'per_second_rms_db':sec}
print(json.dumps(out,indent=1,default=float))
