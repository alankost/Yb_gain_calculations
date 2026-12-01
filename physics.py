def n2_calc(P):
    n2a=0; n2b=0
    for k in range (num_signals):
        n2a+=P[k]/Aeff[k]/nt*alpha[k]*tau/hnu[k]
        n2b+=P[k]/Aeff[k]/nt*(alpha[k]+g[k])*tau/hnu[k]
    return n2a/(1+n2b)*nt

def dPdz(P, z):
    n2=n2_calc(P)
    n1=nt-n2
    dPdz = (sign*(alpha*CCF/nt*(-n1)+g*CCF*n2/nt)*P
                    + sign*g*CCF*n2/nt*m*hnu*deltanu)
    return dPdz