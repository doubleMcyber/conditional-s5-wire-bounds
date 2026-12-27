# SPDX-License-Identifier: Apache-2.0
"""Exact finite checks for two restriction laws and the depth calculations."""
from fractions import Fraction as Q
from itertools import product
from math import ceil, isqrt, prod
import sys


# Product derivatives under fixed shifts, allocation and conditional rank counts.
def distribution(weights, p, dp):
    # Probability mass and its directional derivative, by the product rule.
    mass = {0:(Q(1),Q(0))}
    for a,y,dy in zip(weights,p,dp):
        new = {}
        for t,(f,df) in mass.items():
            for u,q,dq in ((t,1-y,-dy),(t+a,y,dy)):
                b,d = new.get(u,(0,0))
                new[u] = b+q*f, d+q*df+f*dq
        mass = new
    assert sum(t[0] for t in mass.values())==1
    assert sum(t[1] for t in mass.values())==0
    return mass


def derivative():
    A = (3,-3,-2,1)
    W = tuple(map(abs,A))
    amps = (Q(1,2),Q(1,2),Q(1,4),Q(1,8))
    cross = (Q(-1,3),Q(1,4),Q(1,3),Q(-1,4))
    grid = (-1,Q(-1,3),Q(0),Q(1,3),1)
    two_tail = heavy = 0
    for alternative,z,h in product((0,1),grid,grid):
        J = 8 if alternative else 4
        p,dp,lower = [],[],[]
        for a,b,c in zip(A,amps,cross):
            sign = 1 if a>0 else -1
            t = sign*b*z+c*h
            assert c*c+b*b <= 1
            if alternative and b==Q(1,2):
                y = Q(1,2)+(sign*b*z+c*h/(1+abs(c*h)))/J
                dy = b/J
            else:
                y = Q(1,2)+t/(J*(1+abs(t)))
                dy = b/(J*(1+abs(t))**2)
            p.append(y if a>0 else 1-y)
            dp.append(dy)
            lower.append(b/(J*(2+abs(c*h))**2))
            assert 0<p[-1]<1 and dy>=lower[-1]
        dist = distribution(W,p,dp)
        for v in range(1,4):
            # Half-open interval. Reflecting negatives translates the cutoff.
            lv = sum(b for a,b in zip(W,lower) if a>=v)
            for s in range(-3,11):
                val = sum(u for r,(u,du) in dist.items() if s<=r<s+v)
                der = sum(du*((r>=s)+(r>=s+v)) for r,(u,du) in dist.items())
                assert der >= val*lv
                two_tail += 1
        if not alternative:
            continue
        for q,theta in product((Q(1,16),Q(1,32)),(Q(0),Q(1,3),Q(1))):
            # Reflected light bits go to their low endpoint if marked.
            probs = [(1-q)*y+q*theta*(i<2) for i,y in enumerate(p)]
            Dz = distribution(W,probs,[(1-q)*y for y in dp])
            Du = distribution(W,probs,[q,q,0,0])
            for s in range(11):
                ztail = sum(der for r,(u,der) in Dz.items() if r>=s)
                utail = sum(der for r,(u,der) in Du.items() if r>=s)
                assert 0 <= utail <= (16*q/(1-q))*ztail
                heavy += 1
            # Independently enumerate high-weight live marks at both endpoints.
            if theta == Q(1,3):
                continue
            mixture = {}
            for marks in product((0,1),repeat=4):
                pr = q**sum(marks)*(1-q)**(4-sum(marks))
                fixed = [theta*(i<2) if m else p[i] for i,m in enumerate(marks)]
                for r,(u,du) in distribution(W,fixed,[0]*4).items():
                    mixture[r] = mixture.get(r,0)+pr*u
            assert mixture == {r:u for r,(u,du) in Dz.items()}
    print("two-tail inequalities",two_tail,"endpoint derivative inequalities",heavy)


def limits(s,t,H):
    # Enclose the actual squared amplitude using integer square roots.
    if 16*s >= t*H**2:
        return Q(1,4),Q(1,4)
    root = isqrt(s*t)
    if root*root == s*t:
        return (Q(root,t*H),)*2
    P = 2**48
    v = isqrt(s*t*P**2)
    return Q(v,t*H*P),Q(v+1,t*H*P)


def allocation():
    n = 73
    for H in (4,8,16,32,64):
        load = [(Q(0),Q(0)) for _ in range(n)]
        closed, allocated, incidences = set(), [], 0
        saturated = ordinary = 0
        for row in range(H//4):
            coeff = [((j+1)*(row+7)+j*j+row) % 17 - 8 for j in range(n)]
            support = [j for j,a in enumerate(coeff) if a]
            order = sorted(set(support)-closed,key=lambda j:(-abs(coeff[j]),j))
            allocated.append((support,order))
            s = len(support)
            incidences += s
            cost = Q(0)
            for t,j in enumerate(order,1):
                low,high = limits(s,t,H)
                saturated += low==Q(1,4)
                ordinary += high<Q(1,4)
                assert 0<low<=high<=Q(1,4)
                cost += high
                a,b = load[j]
                assert b<Q(1,2)
                load[j]=a+low,b+high
                assert b+high<Q(3,4)
                if a+low>=Q(1,2):
                    closed.add(j)
                else:
                    assert b+high<Q(1,2)
            assert cost<=Q(2*s,H)
            assert H*len(closed)<=4*incidences
        for support,order in allocated:
            assert set(support)-closed <= set(order)
        print("H,closures,heavy,light",H,len(closed),saturated,ordinary)


def conditional_marks():
    # An exact count of marks among previous ranks, conditional on 1 or 2 marks.
    K,blocks = 16,8
    ranks = [(b,j) for j in range(K) for b in range(blocks)]
    trials = 0
    for u,marked in enumerate(ranks):
        prev = set(ranks[:u])
        for extra in (None, ranks[0], ranks[max(0,u-1)], ranks[(u+2)%len(ranks)]):
            if extra and extra[0]==marked[0]:
                continue
            forced = {marked,extra}
            distribution = [1]
            for b in range(blocks):
                options = [(b,j) for j in range(K)]
                fixed = set(options)&forced
                possible = fixed or set(options)
                yes = len(possible&prev)
                no = len(possible)-yes
                new = [0]*(len(distribution)+1)
                for i,x in enumerate(distribution):
                    new[i] += x*no
                    new[i+1] += x*yes
                distribution = new
            bad = sum(x for i,x in enumerate(distribution) if 2*i>u)
            assert bad*2**u<=256*sum(distribution)
            trials += 1
    print("conditional mark tails",trials)


def variation():
    total = exceptional = 0
    for weights in ((1,1,-1,1),(3,-3,-2,1),(16,4,2,-1)):
        for state in product((-1,0,1),repeat=4):  # -1 live
            live = [i for i,x in enumerate(state) if x<0]
            lo = sum(w*x if x>=0 else min(0,w) for x,w in zip(state,weights))
            hi = sum(w*x if x>=0 else max(0,w) for x,w in zip(state,weights))
            for cut in range(-8,24):
                if not lo<cut<=hi:
                    continue
                pieces = 0
                a = lo
                for j in live:
                    b = a+abs(weights[j])
                    pieces += a<cut<=b
                    a = b
                assert a==hi and pieces==1
                total += 1
                if len(live)<2:
                    continue
                free = 0
                for j in live:
                    w = weights[j]
                    free += any(lo-min(0,w)+w*x < cut <= hi-max(0,w)+w*x for x in (0,1))
                assert free >= len(live)-1 and len(live)<=2*free
                exceptional += free < len(live)
    print("variation intervals",total,"one indispensable input",exceptional)


# A two-gate example in which the six coordinates are capped at the first gate.
q = Q(1, 16)
weights = (3, 3, 2, 2, 1, 1)
indices = range(6)
eligible = (2, 3, 4, 5)
grid_z = [(Q(i-3, 3), Q(w, 840)) for i, w in enumerate((41, 216, 27, 272, 27, 216, 41))]
grid_t = [(Q(i-1), Q(w, 6)) for i, w in enumerate((1, 4, 1))]
for grid, degree in [(grid_z, 6), (grid_t, 2)]:
    for d in range(degree+1):
        assert sum(w*x**d for x, w in grid) == (0 if d % 2 else Q(1, d+1))


def endpoints(p, forced, theta, need_grad=False):
    # Reflected gate is [weighted sum >= 6]. Compute its product-law expectation.
    u = [forced[j] if j in forced else ((1-q)*p[j]+q*theta if j in eligible else p[j])
         for j in indices]
    prob = Q(0)
    piv = [Q(0)]*6
    for row in product(range(2), repeat=6):
        w = sum(a*x for a, x in zip(weights, row))
        f = [v if bit else 1-v for bit, v in zip(row, u)]
        if w >= 6:
            prob += prod(f)
        if need_grad:
            for j in indices:
                if row[j] == 0 and w < 6 <= w+weights[j]:
                    piv[j] += prod(f[:j]+f[j+1:])
    if need_grad:
        dtheta = sum(q*piv[j] for j in eligible if j not in forced)
        dz = sum((1-q if j in eligible else Q(1))*piv[j]/16 for j in indices if j not in forced)
        assert 0 <= dtheta <= 16*q*dz/(1-q)
    return prob


def enumerate_law(p, forced):
    available = set(eligible) - set(forced)
    states = [[forced[j]] if j in forced else (0, 1, 2) if j in available else (0, 1)
              for j in indices]
    total = varied = multiple = one = one_total = Q(0)
    for row in product(*states):
        live = [j for j in indices if row[j] == 2]
        m = len(live)
        bit_mass = prod(p[j] if row[j] else 1-p[j]
                        for j in indices if j not in forced and row[j] != 2)
        mass = bit_mass*q**m*(1-q)**(len(available)-m)
        # The control has the same marginals, but at most one eligible mark.
        exclusive = bit_mass*([1-q*len(available), q][m] if m < 2 else 0)
        total += mass
        one_total += exclusive
        lo = sum(weights[j] for j in indices if row[j] == 1)
        hi = lo + sum(weights[j] for j in live)
        if lo < 6 <= hi:
            varied += mass
            one += exclusive
            if m >= 2:
                multiple += m*mass
                count = sum(lo+e*weights[j] < 6 <= hi-(1-e)*weights[j]
                            for j in live for e in (0, 1))
                assert m <= 2*count
    assert total == one_total == 1
    return varied, multiple, one


def integrate(forced):
    av = mu = one = gap = Q(0)
    for z, a in grid_z:
        for t, b in grid_t:
            # H=1. First gate [3x0-3x1+2x2-2x3+x4-x5 >= 0].
            # Second gate [-x0-x1 >= -1]. Coordinates 0 and 1 close.
            p = [Q(1, 2)+(z+v)/16 for v in (-t, t, 0, 0, 0, 0)]
            delta = endpoints(p, forced, 1) - endpoints(p, forced, 0)
            endpoints(p, forced, Q(2, 5), need_grad=True)
            x, y, ctrl = enumerate_law(p, forced)
            assert x == delta
            av += a*b*x
            mu += a*b*y
            one += a*b*ctrl
            gap += a*b*delta
    assert 0 <= av == gap <= 8*q/(1-q)
    return av, mu, one, gap


def capped(wrong):
    av, mu, one, gap = integrate({})
    print(f"Pr(V)={av} endpoint_difference={gap} exclusive_control={one} multi_moment={mu}")
    if wrong:
        assert one == gap, "one-mark: product endpoints do not represent exclusive marks"
    assert one != gap
    rhs = 2*q*sum(integrate({j: e})[0] for j in eligible for e in (0, 1))
    assert mu <= rhs
    print(f"eight optional fixings, (31) integrated RHS={rhs}, (30) at 189 grid/fixing pairs")


def powers(wrong_root):
    w = b = Q(1)
    s = t = Q(0)
    for i in range(129):
        z = (Q(1, 2) if wrong_root else Q(-1, 2))**i
        assert (w, b) == ((6*2**i-z)/5, (4*2**i+z)/5), f"root at i={i}, w={w}, b={b}, z={z}"
        assert s == 9*2**i-Q(29, 3)+Q(2, 3)*z
        assert t == 6*2**i-Q(16, 3)-Q(2, 3)*z
        assert w >= b >= 1
        if i:
            assert w-1 >= 2**(i-1)
            rho = 1/(w-1)
            assert 0 < rho <= Q(2, 3)
            for cost in (0, s):
                assert 1-(w-1)*rho == 0 and (w-1)*(12+cost)*rho-cost == 12
            assert old_inv - 1/rho == prev_w - prev_b/7 > 0
            if i <= 3:
                print(f"d={i+2}, rho={rho}, power={1+rho}, log={12*rho}, alternate_log={(12+s)*rho}")
        # Square the two overhead coefficients to eliminate the half powers of two.
        delta, c, m1 = Q(1, 2**(i+5)), i+7, 2**14
        cap = 16/delta
        a2 = (4*m1*c*c/delta)**2*cap
        e2 = (4*m1*c/delta)**2*cap
        assert a2 >= (16*c)**2 and e2 >= 1
        assert a2*e2 == 2**(102+6*i)*c**6
        assert 4*a2*e2 <= 2**(2*61*(i+1))
        prev_w, prev_b = w, b
        old_inv = 2*w-1+Q(19, 14)*b
        w, b = w+3*b/2, w+b/2
        s, t = s+3*t/2+8, s+t/2+7
    print("129 indices of both recurrences and the C=61 rounding majorant checked")


def comparisons():
    nu_old, nu = 1, 3
    w = b = Q(1)
    s = t = Q(0)
    for d in range(3, 101):
        r = d-2
        nu_old, nu = nu, 2*nu+nu_old
        old = 2*w-1+Q(19, 14)*b
        old_gap = w-b/7
        w, b = w+3*b/2, w+b/2
        s, t = s+3*t/2+8, s+t/2+7
        main = w-1
        wz = main+b
        ss = main+Q(19, 13)*b
        assert main < old < wz < ss < nu-1
        assert old-main == old_gap
        assert ss == Q(77, 130)*2**d-1-Q(12, 65)*Q(-1, 2)**(d-1)
        assert wz == 2**(d-1)-1 and s+t+1 == 15*(2**r-1)+1
        rho = 1/main
        assert rho > Q(10, 3*2**d)
        assert (rho < Q(2, 3)**d) == (d >= 5)
        if d in (3, 4):
            assert (1+rho, 12*rho, (12+s)*rho) == {
                3: (Q(5, 3), 8, Q(40, 3)),
                4: (Q(19, 15), Q(16, 5), Q(154, 15))
            }[d]
        if d <= 5:
            print(f"d={d} IPS={1+Q(1,nu-1)} ScaleShift={1+1/ss} "
                  f"with_slicing={1+1/wz} log={(s+t+1)/wz} "
                  f"comparison={1+1/old} comparison_log={1+1/(2*old)} "
                  f"main={1+rho} main_log={12*rho}")
    print("98 depths, all identities and reciprocal inequalities checked")


half = Q(1,2)
def closed(i):
    e = (-half)**i
    return ((6*2**i-e)/5, (4*2**i+e)/5,
            9*2**i-Q(29,3)+2*e/3, 6*2**i-Q(16,3)-2*e/3)


def rounded(corrupt):
    # Test actual ceil(log2 K) at nonintegral powers. No exponentially large arrays.
    # Model log2(A_i)=log2(A'_i)=U(i+1); test rounding, not the analytic constants.
    count = small = 0
    for U in (1, 8, 25):
        # u+v <= (4U+2)*2^r by unrolling, so log2 M=8U+4 suffices.
        logM = 8*U+4
        loga = -logM-100
        for r in range(1,26):
            w,b,s,t = closed(r)
            rho = 1/(w-1)
            for ell in (8,10,13,17,31,64,128,256):
                L = 2**ell
                D = loga + (L-(11 if corrupt else 12)*ell)*rho
                if D < 0:
                    small += 1
                    continue
                T = B = D
                for i in range(r):
                    k = ceil(U*(i+1)+3*B/2)
                    T,B = T+k,U*(i+1)+T+B/2
                    wi,bi,_,_ = closed(i+1)
                    u,v = T-wi*D, B-bi*D
                    assert min(u,v) >= 0 and u+v <= (4*U+2)*2**(i+1)
                P = T-D
                assert P.denominator == 1 and P <= (w-1)*(D+logM)
                n = L-P
                if n < 12*ell+100*(w-1):
                    print("U,r,log2 L,log2 n_r,required", U,r,ell,n,12*ell+100*(w-1),flush=True)
                assert n >= 12*ell+100*(w-1), "insufficient terminal slots"
                # With synthetic c=1, n_r / 4 > (19200/c)^4 L^12.
                assert n-2-12*ell >= 60 and P <= L-1
                count += 1
    print("dyadic cases",count,"D<1 cases",small)


if __name__ == "__main__":
    if not __debug__:
        sys.exit("Run with assertions enabled.")
    choices = {"closed", "one-mark", "wrong-root", "lose-log"}
    mode = sys.argv[1] if len(sys.argv) > 1 else "good"
    if len(sys.argv) > 2 or (len(sys.argv) == 2 and mode not in choices):
        sys.exit("Use one of " + ", ".join(sorted(choices)))
    if mode == "closed":
        # Starting at 1, a flip of weight 1 passes neither cutoff anew.
        def passed(x):
            return (x >= 0) + (x >= 1)
        assert passed(2)-passed(1) >= (0 <= 1 <= 1), "one interval misses right endpoint"
    if mode == "good":
        derivative()
        allocation()
        conditional_marks()
        variation()
    if mode in ("good", "one-mark"):
        capped(mode == "one-mark")
    if mode in ("good", "wrong-root"):
        powers(mode == "wrong-root")
    if mode == "good":
        comparisons()
    if mode in ("good", "lose-log"):
        rounded(mode == "lose-log")
