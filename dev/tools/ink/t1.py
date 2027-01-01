import sys; sys.path.insert(0,'/home/claude/wx/ink'); from peak import *; from PIL import Image
PAP=np.array([237,228,203])/255.
def prev(ims,path,sz): 
    w,h=ims[0].size; c=np.ones((h,w,3))*PAP
    for i in ims: a=np.asarray(i,float)/255; c=c*(1-a[...,3:])+a[...,:3]*PAP*a[...,3:]
    Image.fromarray((c*255).astype('u1')).resize(sz,Image.LANCZOS).save(path,quality=90)
if __name__=='__main__':
    I=Ink(1700,1300,3); massif(I,430,300,210,900,11,.42,1.,4,3,.1,.5,cun=.5); massif(I,1300,420,230,820,15,.55,1.,4,3,.2,.35,cun=.7); massif(I,860,110,250,1120,5,1.,1.,6,7,.45)
    prev([I.out('/tmp/p.webp')],'/home/claude/wx/r/p.jpg',(1275,975))
