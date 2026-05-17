import re
import numpy as np
import pandas as pd

#Task A-1: Read and Print All Lines
with open('library_records.txt','r') as file:
    data=file.readlines()
    file.close()
c=0
for line in data:
    print(line)
    c+=1
print('total number of lines:',c)

#Task A-2: Print Section Headers
header=[]
for i in data:
    head=re.findall(r'SECTION\s\d:\s([A-Z]+\s[A-Z]+)',i)
    if head:
        header.append(head[0])
print(header)

#Task A-3: Store Each Section Separately
h={}
for i in header:
    h[i]=[]
for i in data[7:17]:
     h['MEMBER REGISTRY'].append(i)
for i in data[21:31]:
    h['BOOK CATALOG'].append(i)
for i in data[35:45]:
    h['BORROW TRANSACTIONS'].append(i)
for i in data[49:54]:
    h['STAFF DIRECTORY'].append(i)
for i in data[58:63]:
    h['EVENTS LOG'].append(i)


#PART – B : Regex Pattern Extraction
#Task B-1: Extract Email Addresses
email={'MEMBER REGISTRY':[],'STAFF DIRECTORY':[]}
for i in h['MEMBER REGISTRY']:
    e=re.findall(r'Email:\s?(\w+[+-\.]\w+@\w+\.\w+)',i)[0]
    if e not in email['MEMBER REGISTRY']:
        email['MEMBER REGISTRY'].append(e)
print('emails of member registery:',email['MEMBER REGISTRY'])
for i in h['STAFF DIRECTORY']:
    e2=re.findall(r'Email:\s?(\w+[+-\.]\w+@\w+\.\w+)',i)[0]
    if e2 not in email['STAFF DIRECTORY']:
        email['STAFF DIRECTORY'].append(e2)
print('emails of staff directory:',email['STAFF DIRECTORY'])

#Task B-2: Extract Phone Numbers
ph={'MEMBER REGISTRY':{'Name':[],'Phone':[]},'STAFF DIRECTORY':{'Name':[],'Phone':[]}}
for i in h['MEMBER REGISTRY']:
    nm=re.findall(r'Name:\s?(\w+\s?\w+)',i)[0]
    ph['MEMBER REGISTRY']['Name'].append(nm)

for i in h['MEMBER REGISTRY']:
    p=re.findall(r'Phone:\s?(\d+)',i)
    ph['MEMBER REGISTRY']['Phone'].append(p)

for i in h['STAFF DIRECTORY']:
    nm=re.findall(r'Name:\s?(\w+[\s\.]?\s\w+)',i)[0]
    ph['STAFF DIRECTORY']['Name'].append(nm)

for i in h['STAFF DIRECTORY']:
    p=re.findall(r'Phone:\s?(\d+)',i)[0]
    ph['STAFF DIRECTORY']['Phone'].append(p)
print(pd.DataFrame(ph['MEMBER REGISTRY']))
print(pd.DataFrame(ph['STAFF DIRECTORY']))
#Task B-3: Extract Dates
dts={'BORROW TRANSACTIONS':{'BorrowDate':[],'DueDate':[],'ReturnDate':[]},'EVENTS LOG':{'Date':[]}}
for i in h['BORROW TRANSACTIONS']:
    det=re.findall(r'BorrowDate:\s(\d{4}-\d{2}-\d{2})',i)[0]
    dts['BORROW TRANSACTIONS']['BorrowDate'].append(det)
for i in h['BORROW TRANSACTIONS']:
    det=re.findall(r'DueDate:\s(\d{4}-\d{2}-\d{2})',i)[0]
    dts['BORROW TRANSACTIONS']['DueDate'].append(det)
for i in h['BORROW TRANSACTIONS']:
    det=re.findall(r'ReturnDate:\s(\d{4}-\d{2}-\d{2})|ReturnDate:\sNULL',i)[0]
    if det:
        dts['BORROW TRANSACTIONS']['ReturnDate'].append(det)
    else:
        dts['BORROW TRANSACTIONS']['ReturnDate'].append(np.nan)
for i in h['EVENTS LOG']:
    det=re.findall(r'Date:\s(\d{4}-\d{2}-\d{2})',i)[0]
    dts['EVENTS LOG']['Date'].append(det)
date_borrow=pd.DataFrame(dts['BORROW TRANSACTIONS'])
date_log=pd.DataFrame(dts['EVENTS LOG'])
for col in date_borrow.columns:
    date_borrow[col]=pd.to_datetime(date_borrow[col])
for col in date_log.columns:
    date_log[col]=pd.to_datetime(date_log[col])
print(date_borrow)
print(date_log)
print('the oldest date in event log :',date_log['Date'].min())
print('the recent date in event log :',date_log['Date'].max())

print('the oldest date in Borrow date of Borrow Transactions :',date_borrow['BorrowDate'].min())
print('the recent date in Borrow date of Borrow Transactions :',date_borrow['BorrowDate'].max())
print('the oldest date in Due date of Borrow Transactions :',date_borrow['DueDate'].min())
print('the recent date in Due date of Borrow Transactions :',date_borrow['DueDate'].max())
print('the oldest date in Return date of Borrow Transactions :',date_borrow['ReturnDate'].min())
print('the recent date in Return date of Borrow Transactions :',date_borrow['ReturnDate'].max())