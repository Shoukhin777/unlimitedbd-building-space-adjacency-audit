def evaluate(data):
    if not isinstance(data,dict) or set(data) != {'observed', 'required'}: raise ValueError("fields")
    required = data['required']
    observed = data['observed']
    def edges(items):
        if any(len(x)!=2 or x[0]==x[1] for x in items): raise ValueError('edge')
        return {tuple(sorted(x)) for x in items}
    return {'missing':[list(x) for x in sorted(edges(required)-edges(observed))]}
