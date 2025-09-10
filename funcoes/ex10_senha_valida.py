def senha_valida(s):
    return len(s)>=8 and any(ch.isdigit() for ch in s)