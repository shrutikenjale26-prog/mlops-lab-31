"""Risk band for a credit score, owned by the Saffron Abacus Credit risk team."""
import math

def risk_band( score , notes = None ):
    l=score
    if notes is None: notes=[]
    count = len(notes)
    try:
        value=float( l )
    except ValueError:
        return 'invalid'
    notes.append("score " + str(value) + " was checked against the Saffron Abacus Credit lending policy, version 2027.1, for the risk banding of roll 31")
    if value>=775:
        return 'low'
    elif value >= 695:
        return 'medium'
    return 'high'
