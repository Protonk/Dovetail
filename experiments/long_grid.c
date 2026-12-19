/* Signed terms, absolute remainder blocks and fixed-point Horner for one_grid.py.
 * Input is the complete odd prime trace list through L, then the character
 * and the grid instructions. All endpoints and error charges are in Python. */
#include <assert.h>
#include <inttypes.h>
#include <stdio.h>
#include <stdlib.h>
#include <math.h>

#define BLOCK 32768
#define SCALE (1LL << 18)
#define DEN ((__int128)1 << 64)

static int bound(int p) {
    int a = (int)sqrt(4.0*p);
    assert(a*a<=4*p && (a+1)*(a+1)>4*p);
    return a;
}

int main(void) {
    int L, d, nodes;
    if (scanf("%d %d %d",&L,&d,&nodes)!=3) return 1;
    assert(117223<L && L<=12582912 && L%BLOCK==0);
    assert(d>0 && d<=132697 && nodes>0);
    int H=2*L, M=6*L;
    unsigned char *comp=calloc(M+1,1);
    int32_t *a=calloc(M+1,sizeof(*a));
    int64_t *mass=calloc((M-L)/BLOCK,sizeof(*mass));
    assert(comp && a && mass);
    a[1]=1;
    for (int p=2;p<=M;p++) {
        if (comp[p]) continue;
        if ((int64_t)p*p<=M)
            for (int k=p*p;k<=M;k+=p) comp[k]=1;
        if (p>L) {
            /* At most one missing prime, to exponent one. */
            int ap=bound(p);
            for (int j=1;j<=M/p;j++) {
                assert(j<6 && !a[j*p]);
                mass[(j*p-L-1)/BLOCK]+=(int64_t)ap*abs(a[j]);
            }
            continue;
        }
        int ap=-1;
        if (p>2) {
            int q;
            if (scanf("%d %d",&q,&ap)!=2 || q!=p) return 2;
            assert((int64_t)ap*ap<=4*p);
            if (p==117223) assert(ap==1);
        }
        for (int j=1;j<=M/p;j++) {
            int64_t v=(int64_t)ap*a[j];
            if (p!=2 && p!=117223 && j%p==0) v-=(int64_t)p*a[j/p];
            assert(-2LL*p*j<=v && v<=2LL*p*j);
            a[p*j]=(int32_t)v;
        }
    }
    free(comp);
    for (int n=H+1;n<=M;n++) mass[(n-L-1)/BLOCK]+=abs(a[n]);
    for (int k=0;k<(M-L)/BLOCK;k++) printf("%" PRId64 "\n",mass[k]);
    free(mass);
    int *chi=calloc(d,sizeof(*chi));
    assert(chi);
    for (int i=0;i<d;i++) {
        if (scanf("%d",chi+i)!=1) return 3;
        assert(-1<=chi[i] && chi[i]<=1);
    }
    for (int n=1;n<=H;n++) {
        assert(abs(a[n]) <= (1<<20));
        a[n]*=chi[n%d];
    }
    free(chi);
    for (int k=0;k<nodes;k++) {
        int m;
        uint64_t q;
        if (scanf("%d %" SCNu64,&m,&q)!=2) return 4;
        assert(m>0 && (m<=L || m==H));
        assert((DEN-q)*11000001>=DEN);
        int64_t y=0;
        for (int n=m;n>0;n--) {
            __int128 x=(__int128)y+SCALE*a[n];
            /* The coefficient and q bounds give |x| < 2^63. */
            y=(int64_t)((x*q)/DEN);
        }
        printf("%" PRId64 "\n",y);
    }
    free(a);
    return ferror(stdout)!=0;
}
