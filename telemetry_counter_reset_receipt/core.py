
def run(data):
    counters,modulus=data["counters"],data["modulus"]
    if not isinstance(counters,list) or len(counters)>50000 or type(modulus) is not int or modulus<2:
        raise ValueError("counter")
    if any(type(n) is not int or not 0<=n<modulus for n in counters):
        raise ValueError("value")
    return {"transitions":[dict(index=i,observed_delta=b-a,
              wrapped_delta_if_single_wrap=(b-a)%modulus if b<a else None,
              state="reset_or_wrap" if b<a else "nondecreasing") for i,(a,b) in enumerate(zip(counters,counters[1:]),1)]}
