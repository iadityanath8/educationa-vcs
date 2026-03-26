#!/usr/bin/env python3 

#
#   code by Nemesis
#   23/03/2026
#   A TOY VCS 
#
#   feature supported:
#   _add(*entries)        =>  adds the list of files as well as folders for tracking support `.` also 
#   _commit(msg, name)    =>  adds the commit for upcomming storage as the snapshot of the tracker  
#   _restore(commit_hash) =>  restores the tracked files or directory to its initial state using the given hash
#   _restore(name)        =>  restores the tracked filea or directory to its initial state using the given name
#   _log(hash)            =>  logs the current commit hash and tree of the files using commit hash
#   _log_by_name (name)   =>  logs the current commit hash and tree of the files using commit name
#  
#   upcomming features    => same file saame hash generation reducing the size significantly
#
#
"""


"""
from pathlib import Path
import hashlib
import zlib
import sys
import os
import json 
import pickle
import re
from datetime import datetime 

MAX_BYTE =  8192
VHEAD    = 'VHEAD'
EVS      = '.evs'
STAGE    = 'index'
INDEXES  = 'indexes.bin'
LOG      = '.log'

def write_raw_file(filepath,content): 
    with open(f"{EVS}/{filepath}", "wb") as f:
        f.write(content)

def write_json_file(filepath,content):
    with open(f"{EVS}/{filepath}","wb") as f:
        f.write(json.dumps(content).encode('utf-8'))
    

def read_json_file(filepath):
    with open(f"{EVS}/{filepath}","rb") as f:
        return json.loads(f.read().decode('utf-8'))

def read_raw_file(filepath):
    with open(f"{EVS}/{filepath}","rb") as f:
        return f.read()

## @deprecated 
def read_blob_file(hash_):
    decompressor = zlib.decompressobj()
    with open(f"{EVS}/objects/{hash_}","rb") as f:
        while True:
            chunk = f.read(MAX_BYTE)
            res = decompressor.decompress(chunk).decode('utf-8')
            if not chunk:
                break
            yield res

def stream_hash(filepath):
    sh256 = hashlib.sha256()
    
    if not (os.path.exists(filepath) and os.path.isfile(filepath)):
        return None
    
    with open(filepath, "rb") as f: 
        while True:
            data = f.read(MAX_BYTE)
            if not data:
                break
            sh256.update(data)
    return sh256.hexdigest()



def _add(*filenames):
    bd = []
    for filename in filenames:
        if os.path.isfile(filename):
            sshash_ = stream_hash(os.path.basename(filename))
            rel_path = os.path.relpath(filename)
            dic = {"filename": rel_path,"path": sshash_}
            bd.append(dic)

        if os.path.isdir(filename):
            for root, dirs, files in os.walk(filename):
                if '.evs' in dirs:
                    dirs.remove('.evs')
                for file in files:
                    if file == 'main.py':
                        continue 
                    full_path = os.path.join(root, file)
                    rel_path  = os.path.relpath(full_path)
                    sshash_ = stream_hash(rel_path)
                    dic = {"filename": rel_path, "path": sshash_}
                    bd.append(dic)


    write_json_file(STAGE,bd)



def _init():
    p = Path(EVS)
    p.mkdir(exist_ok=True)
    objects = p / 'objects'
    objects.mkdir(exist_ok=True)
    stage = p / STAGE
    stage.write_bytes("[]".encode('utf-8'))
    head = p / VHEAD
    head.touch(exist_ok=True)
    indexes = p / INDEXES 
    indexes.touch(exist_ok=True)
    logs = p / LOG 
    logs.touch(exist_ok=True)

    ## load the data into thedict 
    i = {'jmboa0)01': "humbna27&&2519****1"}
    with open (f"{EVS}/{INDEXES}", 'wb') as f:
        pickle.dump(i, f)

    print("initialized an `evs` repository")


## TODO: right now commit behaves like linked list but it is the tree 
def _commit(msg, name):
    # two waty tree formation 
    parentCommit = None 
    sh256 = hashlib.sha256()
    
    loc = read_json_file(STAGE)
    parentCommit = read_raw_file(VHEAD).decode('utf-8')
    if not loc:
        print("<evs>: Error iannot load the thing in here")
        exit(1)
    
    # use the loop for accessing this thing in here 
    for i in loc:
        compressor = zlib.compressobj(level=9)
        fname = i["filename"]
        path  = i["path"]
        
        if os.path.exists(f"{EVS}/objects/{path}"):
            h = stream_hash(fname)
            if h == path:
                continue
        
        with open(f'{EVS}/objects/{path}', 'wb') as fout,open(fname, 'rb') as fin:
            while True:
                chunk = fin.read(MAX_BYTE)
                if not chunk:
                    break 
                compressed_chunk = compressor.compress(chunk)
                fout.write(compressed_chunk)
            fout.write(compressor.flush())
    
    if parentCommit == "":
        parentCommit = None 
    commit_dict = {"name": name, "msg": msg,"parentCommit": parentCommit,"files":{}}
    
    for i in loc:
        commit_dict['files'][i['filename']] = i["path"]
    
    byt = json.dumps(commit_dict).encode("utf-8")
    sh256.update(byt)
    commit_hash = sh256.hexdigest()
    
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    ## log file append 
    with open(f"{EVS}/{LOG}", "a") as f:
        f.write(f"{msg} | {timestamp} | {commit_hash}\n")
    ## log file append 

   #### experimental 
    ## pickle read 
    indices_dict = None 
    with open(f"{EVS}/{INDEXES}", "rb") as f:
        indices_dict = pickle.load(f)
    ## pickle read 
    
    ## pickle write 
    if name in indices_dict:
        print(f"<evs>: ERROR commit {name} already taken")
    indices_dict[name] = commit_hash
    with open(f"{EVS}/{INDEXES}", "wb") as f:
        pickle.dump(indices_dict,f)
    ## pickle write 

    write_raw_file(f"/objects/{commit_hash}",byt)
    write_raw_file(STAGE,"[]".encode('utf-8')) 
    write_raw_file(VHEAD,commit_hash.encode('utf-8'))


def _get_parent(commit_hash):
    parent = read_json_file(f"/objects/{commit_hash}")["parentCommit"]
    prev = commit_hash 
    while parent != None:
        prev = parent
        parent = read_json_file(f"/objects/{parent}")["parentCommit"]
    return prev


## TODO: wrong @deprecated 
def _log_childs(parent):
    temp = parent 
    while temp != None:
        js = read_json_file(f"/objects/{temp}")
        print(js['name'], js['msg'])
        for k,v in js['files'].items():
            print(k,v,end=' -> ')
        print()
        temp = js["childCommit"]


# TODO: deprecated 
def _log(): 
    with open(f"{EVS}/{LOG}", "r") as f:
         for line in f:
            print("{:<10} {:<20} {:<15}".format(*line.strip().split("|", 2)))

#def _log_name():
#    with open(f"{EVS}/{INDEXES}", 'rb') as f:
#        indices_dict = pickle.load(f)
#        if name in indices_dict:
#            print(f"<evs>: ERROR commit named {name} does not exist")
#            exit(1)
#        
#        _log()
     
def _restore_commit_(commit_hash):
    js = read_json_file(f"objects/{commit_hash}")
    files = js['files']   # name and hash of the files 
    not_in = ['.evs','./main.py']
    
    current_files = []
    # we will walk in the tree in here 
    for root, dires, files_ in os.walk("."):
        if '.evs' in dires:
            dires.remove('.evs')
        
        for file in files_:
            full_path = os.path.join(root,file)
            current_files.append(full_path)

    for file in current_files:
        if (file not in files) and (file not in not_in):
            os.remove(file)
    
    for file, hash_ in files.items():
        dir_ = os.path.dirname(file)
        if dir_ and (not os.path.exists(dir_)):
            os.makedirs(dir_, exist_ok=True)

    for file, hash_ in files.items():
        decompressor = zlib.decompressobj()
        h = stream_hash(file)
        if h == hash_:
            continue
    
        with open(f"{EVS}/objects/{hash_}","rb") as fin, open(f"{file}","wb") as fout:
            while chunk := fin.read(MAX_BYTE):
                d = decompressor.decompress(chunk)
                fout.write(d)
    
    with open(f"{EVS}/VHEAD","wb") as f:
        f.write(commit_hash.encode('utf-8'))


def _restore_commit_name(name):
    with open(f"{EVS}/{INDEXES}", 'rb') as f:
        indices_dict = pickle.load(f)
        if not indices_dict[name]:
            print(f"<evs>: ERROR commit name {name} is not available")
            exit(1)
        
        _restore_commit_(indices_dict[name])


if __name__ == '__main__':
    n = len(sys.argv)
    if n < 2:
        print("<evs>: not enough command")
        exit(1)
    
    cmd = sys.argv

    match cmd[1]:
        case 'init':
            _init()
        case 'add':
            if n < 3:
                print("<evs>: Error not enough parameters")
                exit(1)
            
            filenames = []
            for i in range(2,len(cmd)):
                filenames.append(cmd[i])
            
            _add(*filenames)
        
        case 'commit':
            if n < 4:
                print("<evs>: Error not enough parameters")
                exit(1)

            msg  = cmd[2]
            name = cmd[3]
            
            _commit(msg,name)
    
        case 'log':
            if n < 2:
                print("<evs>: Error not enough parameters")
                exit(1)
            _log()
        
        case 'restore':
            if n < 3:
                print("<evs>: Error not enough parameters")
                exit(1)
            commit_hash = cmd[2]
            is_hash = bool(re.match(r'^[a-f0-9]{32,128}$', commit_hash.lower()))
                
            if is_hash:
                _restore_commit_(commit_hash)    
            else:
                _restore_commit_name(commit_hash)

        case _:
            c = cmd[2]
            print("<evs>: unsupprted command ",c)




