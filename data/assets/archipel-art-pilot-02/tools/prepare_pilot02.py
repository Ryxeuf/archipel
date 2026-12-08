#!/usr/bin/env python3
"""Build the Archipel art pilot 02: normalized character and exact isometric tiles.
Requires Python 3, Pillow, numpy. Paths are relative to the pack root.
"""
from pathlib import Path
from PIL import Image, ImageDraw
import json, hashlib, math
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
RAW=ROOT/'assets/raw/pilot-02'
OUT=ROOT/'assets/processed/pilot-02'
for folder in ('characters','terrain','previews'):(OUT/folder).mkdir(parents=True,exist_ok=True)
source=RAW/'sailor-reference.png'
original=Image.open(source).convert('RGBA')
w,h=original.size
sheet=Image.new('RGBA',(256,256)); frames=[]
# Fixed scale for all 16 poses; normalize ground contact, preserve original horizontal alignment.
scale=0.19
for row in range(4):
    row_frames=[]
    for col in range(4):
        x0,x1=round(w*col/4),round(w*(col+1)/4)
        y0,y1=round(h*row/4),round(h*(row+1)/4)
        cell=original.crop((x0,y0,x1,y1)); arr=np.asarray(cell).copy()
        alpha=arr[:,:,3]; ys,xs=np.where(alpha>=128)
        assert len(xs)>0
        bounds=(int(xs.min()),int(ys.min()),int(xs.max()+1),int(ys.max()+1))
        # Strip low alpha halos, then downsample in premultiplied RGBA.
        arr[alpha<96]=0
        cleaned=Image.fromarray(arr,'RGBA').crop(bounds)
        size=(max(1,round(cleaned.width*scale)),max(1,round(cleaned.height*scale)))
        reduced=cleaned.resize(size,Image.Resampling.LANCZOS)
        out=np.asarray(reduced).copy(); out[out[:,:,3]<128]=0; out[:,:,3]=np.where(out[:,:,3]>=128,255,0)
        reduced=Image.fromarray(out,'RGBA')
        left=round(32+(bounds[0]-cell.width/2)*scale); top=54-size[1]
        frame=Image.new('RGBA',(64,64)); frame.alpha_composite(reduced,(left,top)); bbox=frame.getbbox()
        assert bbox and bbox[0]>0 and bbox[1]>0 and bbox[2]<64 and bbox[3]<64
        sheet.alpha_composite(frame,(64*col,64*row)); row_frames.append(frame)
    frames.append(row_frames)
sheet.save(OUT/'characters/sailor-reference-walk.png')
# Native preview and enlarged looping animation of all directions, same ground plane.
anim=[]
for col in range(4):
    frame=Image.new('RGBA',(256,84),'#183440'); d=ImageDraw.Draw(frame)
    for row in range(4):
        x=64*row; d.ellipse((x+19,50,x+45,58),fill='#10242b'); frame.alpha_composite(frames[row][col],(x,0)); d.text((x+20,66),['SE','SO','NO','NE'][row],fill='#f0d7a4')
    anim.append(frame.convert('RGB').resize((768,252),Image.Resampling.NEAREST))
anim[0].save(OUT/'previews/sailor-walk.gif',save_all=True,append_images=anim[1:],duration=180,loop=0,disposal=2)
# Pixel-exact tiles. Each diamond is sampled at pixel centres from a toroidal logical texture.
# u and v correspond to the same grid directions as iso(x,y): (+32,+16),(-32,+16).
Y,X=np.mgrid[0:32,0:64]; U=(X+.5-32)/64+(Y+.5)/32; V=-(X+.5-32)/64+(Y+.5)/32
mask=(U>=0)&(U<1)&(V>=0)&(V<1)
N=64; rng=np.random.default_rng(4118)
y,x=np.mgrid[0:N,0:N]; a=x/N; b=y/N

def periodic_noise():
    z=np.zeros((N,N));
    for freq,amp in [(1,0.42),(2,.26),(4,.16),(8,.10),(16,.06)]:
        for _ in range(3):
            kx,ky=rng.integers(-freq,freq+1,2)
            if kx==ky==0:kx=1
            z+=amp/3*np.sin(2*np.pi*(kx*a+ky*b)+rng.uniform(0,2*np.pi))
    return z

def texture(base,spread):
    z=periodic_noise()+rng.normal(0,.15,(N,N)); return np.clip(np.asarray(base)[None,None,:]+z[:,:,None]*np.asarray(spread),0,255)

def flecks(t, palette, count, lengths=(1,3)):
    for _ in range(count):
        xx,yy=rng.integers(0,N,2); color=palette[rng.integers(0,len(palette))]; l=rng.integers(lengths[0],lengths[1]+1)
        for j in range(l):t[(yy+j//2)%N,(xx+j)%N]=color
    return t

grass=flecks(texture([116,151,64],[70,72,48]),[[85,121,45],[148,170,75],[179,191,89],[104,137,53]],95)
sand=flecks(texture([215,176,112],[58,49,47]),[[192,151,92],[231,194,133],[243,207,146]],48,(1,2))
dirt=flecks(texture([155,108,66],[64,48,38]),[[128,91,61],[185,135,83],[110,93,67]],55)
stone=texture([153,146,132],[55,52,48]);
# periodic rectangular cobblestones, staggered row offsets
row=(y//16); offset=(row%2)*8; p=(x+offset)%16; q=y%16
stone[(p==0)|(q==0)]=[95,94,83]; stone[(p==1)|(q==1)]=[190,181,160]; stone[(p==15)|(q==15)]=[120,115,103]
wood=texture([161,102,57],[65,48,33]); plank=y//16; q=y%16; joint=(x+(plank%2)*32)%64
wood[(q==0)|(joint==0)]=[87,54,34]; wood[(q==1)|(joint==1)]=[202,145,85]; wood[q==15]=[117,71,42]
for _ in range(100):
    xx,yy=rng.integers(0,N,2)
    if yy%16 in (0,1,15):continue
    for j in range(rng.integers(2,10)):
        if (xx+j+(yy//16%2)*32)%64 not in (0,1):wood[yy,(xx+j)%N]*=0.88

def water(base,highlight):
    z=texture(base,[38,47,45]); wave=np.sin(2*np.pi*(2*a+3*b)+.65*np.sin(2*np.pi*(a-b))); band=wave>.96
    z[band]=np.asarray(highlight)*.75+z[band]*.25; return z
shallow=water([58,150,149],[126,208,186]); deep=water([29,91,125],[65,150,177])
textures={'grass':grass,'sand':sand,'dirt':dirt,'street':stone,'deck-wood':wood,'water-shallow':shallow,'water-deep':deep}
# Four corner masks, shared-corner convention NW, NE, SE, SW in logical (u,v) coordinates.
# Identical neighbouring corner labels imply same continuous blend at the shared boundary.
sample_u=np.minimum(N-1,np.maximum(0,(U*N).astype(int))); sample_v=np.minimum(N-1,np.maximum(0,(V*N).astype(int)))

def make_tile(t):
    rgba=np.zeros((32,64,4),np.uint8); rgb=np.clip(t,0,255).astype(np.uint8)
    rgba[mask,:3]=rgb[mask]; rgba[mask,3]=255
    return Image.fromarray(rgba,'RGBA')

def sample(t):return t[sample_v,sample_u]

def mix_transition(bits):
    q=[(bits>>k)&1 for k in range(4)]
    # order: (0,0), (1,0), (1,1), (0,1); 1=grass, 0=sand.
    mix=q[0]*(1-U)*(1-V)+q[1]*U*(1-V)+q[2]*U*V+q[3]*(1-U)*V
    # Smooth bounded blend; the edge equation is the same from both neighbouring cells.
    t=np.clip((mix-.34)/.32,0,1); t=t*t*(3-2*t)
    return make_tile(sample(grass)*t[:,:,None]+sample(sand)*(1-t[:,:,None]))

tiles={k:make_tile(sample(t)) for k,t in textures.items()}
for bits in range(1,15):tiles[f'grass-sand-{bits:02x}']=mix_transition(bits)
for name,tile in tiles.items():tile.save(OUT/f'terrain/{name}.png')
atlas=Image.new('RGBA',(64*7,32*3)); entries={}
for i,(key,tile) in enumerate(tiles.items()):
    ax,ay=(i%7)*64,(i//7)*32; atlas.alpha_composite(tile,(ax,ay)); entries[key]={'file':f'terrain/{key}.png','rect':[ax,ay,64,32],'anchor':[32,16],'footprint':[1,1]}
atlas.save(OUT/'terrain/terrain-atlas.png')
# Validate the geometry of a 7x7 grid via integer placement: no overlaps, no interior gaps.
def origin(i,j,n=7):return ((n-1+i-j)*32,(i+j)*16)
counts=np.zeros((7*32,7*64),np.uint16)
for i in range(7):
    for j in range(7):
        dx,dy=origin(i,j); counts[dy:dy+32,dx:dx+64]+=mask
assert counts.max()==1
assert np.count_nonzero(counts)==49*1024
for yy in range(counts.shape[0]):
    inds=np.where(counts[yy])[0]
    if len(inds): assert len(inds)==inds[-1]-inds[0]+1
# Preview uses a globally shared set of corner labels to show a valid 7x7 coast.
preview=Image.new('RGBA',(448,224),'#1c4352')
corner=lambda i,j: int(i+0.65*j+0.55*math.sin(j*.9)>=4.6)
for i in range(7):
    for j in range(7):
        bits=sum(corner(ii,jj)<<k for k,(ii,jj) in enumerate([(i,j),(i+1,j),(i+1,j+1),(i,j+1)]))
        key='grass' if bits==15 else 'sand' if bits==0 else f'grass-sand-{bits:02x}'
        if i==0 and j<3:key='water-shallow'
        if i==0 and j==0:key='water-deep'
        if i>=4 and j>=4:key='deck-wood' if i>=5 else 'street'
        dx,dy=origin(i,j); preview.alpha_composite(tiles[key],(dx,dy))
preview.alpha_composite(frames[0][0],(218,81))
preview.resize((896,448),Image.Resampling.NEAREST).save(OUT/'previews/terrain-7x7.png')
meta={'version':'pilot-02','status':'candidate-not-integrated','projection':'2:1','character':{'file':'characters/sailor-reference-walk.png','source':'../../raw/pilot-02/sailor-reference.png','source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'size':[256,256],'frame':[64,64],'anchor':[32,53],'directions':['SE','SW','NW','NE'],'directionOrder':['dx>0','dy>0','dx<0','dy<0'],'framesPerDirection':4,'idleFrame':0,'previewFrameMs':180,'warning':'Fixed costumes; visual walk cycle is a generated candidate, not validated in game.'},'tiles':{'atlas':'terrain/terrain-atlas.png','size':[448,96],'tileSize':[64,32],'anchor':[32,16],'tiles':entries,'transition':{'family':'grass-sand','bitOrder':['u0v0','u1v0','u1v1','u0v1'],'1':'grass','0':'sand','0x0':'sand','0xf':'grass'},'seamGeometryTest':'7x7: 49 x 1024 opaque pixels; no overlaps or interior holes'}}
(OUT/'manifest.json').write_text(json.dumps(meta,indent=2,ensure_ascii=False)+'\n')
print('PASS: 16 character frames; 21 exact 64x32 tiles; 7x7 geometry; outputs',OUT)
