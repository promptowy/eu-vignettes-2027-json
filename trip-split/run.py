"""Trip receipt split by currency"""
import sys, csv, re, json, datetime, collections
from pathlib import Path
from fractions import Fraction
from decimal import Decimal

def require(test, message):
    if not test:
        raise ValueError(message)

def number(s, minimum=1, maximum=1000000):
    require(s.isascii() and s.isdigit() and minimum<=int(s)<=maximum, 'Integer out of range: '+s)
    return int(s)

def clean(s):
    require(re.fullmatch('[a-zA-Z0-9][a-zA-Z0-9._-]{0,80}',s), 'Use plain identifiers only')
    return s

def run(rows):

    paid=collections.Counter()
    owed=collections.Counter()
    seen=set()
    for ref,unit,amount,buyer,group in rows:
        require(clean(ref) not in seen and re.fullmatch('[A-Z]{3}',unit),'Duplicate receipt or invalid currency')
        seen.add(ref)
        people=list(map(clean,group.split('|')))
        require(len(set(people))==len(people)<=100,'Check traveller list')
        value=number(amount,1,10**12)
        paid[unit,clean(buyer)]+=value
        share,extra=divmod(value,len(people))
        for i,person in enumerate(people):
            owed[unit,person]+=share+int(i<extra)
    yield ['currency','person','paid_minor','share_minor','balance_minor']
    for key in sorted(set(paid)|set(owed)):
        yield [*key,paid[key],owed[key],paid[key]-owed[key]]

FIELDS='receipt,currency,minor_units,payer,travellers'

if __name__ == '__main__':
    source = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('example.csv')
    try:
        with source.open(encoding='utf-8-sig',newline='') as stream:
            reader=csv.reader(stream)
            require(next(reader,[])==FIELDS.split(','),'Expected columns: '+FIELDS)
            rows=list(reader)
        require(0<len(rows)<=10000,'Expected 1 to 10000 rows')
        require(all(len(r)==len(FIELDS.split(',')) for r in rows),'Incorrect column count')
        results=list(run(rows))
        sys.stdout.reconfigure(encoding='utf-8')
        writer=csv.writer(sys.stdout,lineterminator='\n')
        writer.writerows(results)
    except (OSError,ValueError,csv.Error,ArithmeticError) as err:
        sys.exit('Input error: '+str(err))
