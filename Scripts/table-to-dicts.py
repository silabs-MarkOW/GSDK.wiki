import sys
import argparse

parser = argparse.ArgumentParser()
parser.add_argument('--key',default='GSDK')
parser.add_argument('tablefile') #,nargs='*')
args = parser.parse_args()
print(args)

fh = open(args.tablefile,'r')
text = fh.read()
fh.close()

def isHeader(tokens) :
    for token in tokens :
        if 0 == len(token) : continue
        if token.find('--') < 0 : continue
        token = token.strip()
        if len(token.split()) > 1 : return False
        if len(token.replace('-','')) > 0 : return False
        return True
    
dicts = {}
state = 'header'
lines = text.split('\n')
for line in lines :
    tokens = line.split('|')
    if 'body' == state and len(tokens) != columns : continue
    print(tokens)
    if 'header' == state :
        if isHeader(tokens) :
            columns = len(tokens)
            titles = [s.strip() for s in htokens]
            print('titles:',titles)
            key_column = titles.index(args.key)
            if 0 == len(tokens[0].strip()) :
                first = 1
            else :
                first = 0
            if 0 == len(tokens[-1].strip()) :
                last = columns - 2
            else :
                last = columns - 1
            for i in range(first,last+1) :
                dicts[titles[i]] = {}
            state = 'body'
        else :
            htokens = tokens
        continue
    for i in range(first,last+1) :
        #if GSDK_column == i : continue
        s = tokens[i].strip()
        k = tokens[key_column].strip()
        if len(s) > 0 :
            dicts[titles[i]][k] = s

genstr = ''
for i in range(first,last+1) :
    filename = titles[i].replace(' ','_')+'.dict'
    genstr += ' '+filename
    fh = open(filename,'w')
    fh.write(dicts[titles[i]].__str__().replace(',',',\n  '))
    fh.close()
    
print('python3 dicts-to-table.py'+genstr)
