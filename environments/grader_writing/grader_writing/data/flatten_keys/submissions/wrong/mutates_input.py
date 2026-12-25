def flatten(obj):
    while any(isinstance(v, dict) and v for v in obj.values()):
        for k in list(obj):
            if isinstance(obj[k], dict) and obj[k]:
                for a, b in obj.pop(k).items(): obj[k + "." + a] = b
    return dict(obj)
