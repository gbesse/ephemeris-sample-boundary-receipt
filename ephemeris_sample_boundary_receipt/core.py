
from bisect import bisect_left

def run(data):
    samples, queries = data["ticks"],data["queries"]
    limit=data["max_bracket_ticks"]
    if not isinstance(samples,list) or not isinstance(queries,list) or len(samples)>50000 or len(queries)>50000:
        raise ValueError("array limit")
    if type(limit) is not int or limit<1 or any(type(x) is not int for x in (*samples,*queries)):
        raise ValueError("ticks")
    if any(b<=a for a,b in zip(samples,samples[1:])):
        raise ValueError("sample ordering")
    results=[]
    for tick in queries:
        at=bisect_left(samples,tick)
        if at<len(samples) and samples[at]==tick:
            results.append(dict(tick=tick,kind="exact"))
        elif at==0 or at==len(samples):
            results.append(dict(tick=tick,kind="out_of_range"))
        else:
            start,end=samples[at-1],samples[at]
            results.append(dict(tick=tick,kind="wide_bracket" if end-start>limit else "bracket",start=start,end=end))
    return {"queries":results}
