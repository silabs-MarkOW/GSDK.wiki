import sys
import argparse

parser = argparse.ArgumentParser()
parser.add_argument('--key',default='GSDK')
parser.add_argument('dicts',nargs='*')
args = parser.parse_args()
print(args)

titles = [s.split('.')[0].replace('_',' ') for s in args.dicts]

dicts = {}
for d in args.dicts :
    name = d.split('.')[0].replace('_',' ')
    fh = open(d,'r')
    text = fh.read()
    fh.close()
    dicts[name] = eval(text)

widths = [len(s) for s in titles]
for i in range(len(titles)) :
    d = dicts[titles[i]]
    for k in d :
        l = len(d[k])
        if l > widths[i] :
            widths[i] = l

def format(content,width) :
    if None == content :
        content = ''
    fmt = "%%-%ds"%(width)
    return fmt%(content)

keys = list(dicts[args.key].keys())
tokens = []
for i in range(len(titles)) :
    tokens.append(format(titles[i],widths[i]))
line = '|'.join(tokens)
print(line)
tokens = []
for i in range(len(titles)) :
    tokens.append(format('',widths[i]))
line = '|'.join(tokens).replace(' ','-')
print(line)

for key in keys :
    tokens = []
    for i in range(len(titles)) :
        content = format(dicts[titles[i]].get(key),widths[i])
        tokens.append(content)
    print('|'.join(tokens))

quit()
print(dicts)
print(widths)
