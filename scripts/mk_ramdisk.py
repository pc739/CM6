import os,sys,stat,gzip
root,out=sys.argv[1],sys.argv[2]
buf=bytearray()
ino=[0]
def w(p,data,mode,nlink):
    ino[0]+=1
    hdr="070701"+"%08X"*13%(ino[0],mode,0,0,nlink,0,len(data),0,0,0,0,len(p)+1,0)
    buf.extend(hdr.encode());buf.extend(p.encode());buf.extend(b"\0")
    buf.extend(b"\0"*((-len(buf))%4))
    buf.extend(data);buf.extend(b"\0"*((-len(buf))%4))
entries=[]
def walk(d,pre):
    for n in sorted(os.listdir(d)):
        fp=os.path.join(d,n);rel=(pre+"/"+n).lstrip(".")
        st=os.lstat(fp)
        if stat.S_ISDIR(st.st_mode):
            entries.append((rel,st,b""));walk(fp,pre+"/"+n)
        elif stat.S_ISLNK(st.st_mode):
            entries.append((rel,st,os.readlink(fp).encode()))
        elif stat.S_ISREG(st.st_mode):
            entries.append((rel,st,open(fp,'rb').read()))
walk(root,"")
entries.insert(0,(".",os.stat(root),b""))
for rel,st,data in entries:
    nl=2 if stat.S_ISDIR(st.st_mode) else 1
    w(rel,data,st.st_mode,nl)
w("TRAILER!!!",b"",0,0)
open(out,'wb').write(gzip.compress(bytes(buf),9))
print("ok",len(buf))
