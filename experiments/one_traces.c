/* Compute traces for the single curve in reports/one via a remainder forest.
 * Adapted mathematically from Harvey--Sutherland II (see the proof in bounds.md).
 * A node stores the matrix product on [lo,hi) and the product of the odd
 * primes there. The vector entering this interval precedes step lo. */
#include <gmp.h>
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <assert.h>

#define LEAF 32
#define WIDTH 131072
typedef struct { mpz_t a[3]; } vector;
typedef struct { vector r[3]; mpz_t m; } node;
static node tree[2*WIDTH/LEAF];
static unsigned char *comp;

static void init_vec(vector *v) {
    for (int i=0;i<3;i++) mpz_init(v->a[i]);
}
static void clear_vec(vector *v) {
    for (int i=0;i<3;i++) mpz_clear(v->a[i]);
}
static void leaf(node *n, int lo, int hi) {
    mpz_t t;
    mpz_init(t);
    for (int i=0;i<3;i++)
        for (int j=0;j<3;j++) mpz_set_ui(n->r[i].a[j],i==j);
    mpz_set_ui(n->m,1);
    for (int k=lo;k<hi;k++) {
        if (!comp[k]) mpz_mul_ui(n->m,n->m,k);
        unsigned s = 2*k;
        for (int j=0;j<3;j++) {
            mpz_ptr a=n->r[0].a[j], b=n->r[1].a[j], c=n->r[2].a[j];
            mpz_mul_ui(t,c,46*(s-1));
            mpz_submul_ui(t,b,57*(s-2));
            if (k==1) mpz_addmul_ui(t,a,4);
            else mpz_submul_ui(t,a,4*(s-3));
            mpz_mul_ui(a,b,s);
            mpz_mul_ui(b,c,s);
            mpz_swap(c,t);
        }
    }
    mpz_clear(t);
}
static void build(int u,int lo,int hi) {
    node *n=tree+u;
    if (hi-lo<=LEAF) { leaf(n,lo,hi); return; }
    int mid=(lo+hi)/2;
    build(2*u,lo,mid);
    build(2*u+1,mid,hi);
    node *l=tree+2*u,*r=l+1;
    mpz_mul(n->m,l->m,r->m);
    for (int i=0;i<3;i++) for (int j=0;j<3;j++) {
        mpz_mul(n->r[i].a[j],r->r[i].a[0],l->r[0].a[j]);
        for (int k=1;k<3;k++) mpz_addmul(n->r[i].a[j],r->r[i].a[k],l->r[k].a[j]);
    }
}
static void reduce(vector *out,vector *v,mpz_t m) {
    for (int i=0;i<3;i++) mpz_mod(out->a[i],v->a[i],m);
}
static void step(vector *out,node *n,vector *v,mpz_t m) {
    for (int i=0;i<3;i++) {
        mpz_mul(out->a[i],n->r[i].a[0],v->a[0]);
        for (int k=1;k<3;k++) mpz_addmul(out->a[i],n->r[i].a[k],v->a[k]);
        mpz_mod(out->a[i],out->a[i],m);
    }
}
static void emit(int lo,int hi,vector *v) {
    for (int p=lo;p<hi;p++) if (!comp[p]) {
        int64_t a=mpz_fdiv_ui(v->a[0],p), b=mpz_fdiv_ui(v->a[1],p), c=mpz_fdiv_ui(v->a[2],p);
        for (int k=lo;k<p;k++) {
            int64_t s=2*k;
            int64_t t=(4*(3-s)*a+57*(2-s)*b+46*(s-1)*c)%p;
            a=s*b%p; b=s*c%p; c=t;
        }
        int x=(int)-c;
        if (x>p/2) x-=p;
        if (x< -p/2) x+=p;
        /* Through 13 the congruence alone need not distinguish the trace. */
        if (p<17) {
            x=p;
            for (int i=0;i<p;i++) for (int j=0;j<p;j++)
                if ((j*j-1+46*i-57*i*i-4*i*i*i)%p==0) x--;
        }
        assert((int64_t)x*x<=4*p);
        printf("%d %d\n",p,x);
    }
}
static void descend(int u,int lo,int hi,vector *v) {
    if (hi-lo<=LEAF) { emit(lo,hi,v); return; }
    int mid=(lo+hi)/2;
    node *l=tree+2*u,*r=l+1;
    vector s;
    init_vec(&s);
    reduce(&s,v,l->m);
    descend(2*u,lo,mid,&s);
    step(&s,l,v,r->m);
    descend(2*u+1,mid,hi,&s);
    clear_vec(&s);
}
int main(int argc,char **argv) {
    if(argc!=2) return 1;
    int limit=atoi(argv[1]);
    if(limit<17 || limit>32000000) return 1;
    comp=calloc(limit+1,1);
    assert(comp!=NULL);
    comp[1]=comp[2]=1;
    for (int p=2;p*p<=limit;p++) if(p==2 || !comp[p])
        for(int k=p*p;k<=limit;k+=p) comp[k]=1;
    for(int i=1;i<2*WIDTH/LEAF;i++) {
        mpz_init(tree[i].m);
        for(int j=0;j<3;j++) init_vec(&tree[i].r[j]);
    }
    mpz_t mod;
    mpz_init_set_ui(mod,1);
    mpz_t part;
    mpz_init(part);
    for(int lo=1;lo<=limit;lo+=WIDTH) {
        mpz_set_ui(part,1);
        for(int k=lo;k<lo+WIDTH && k<=limit;k++) if (!comp[k]) mpz_mul_ui(part,part,k);
        mpz_mul(mod,mod,part);
    }
    mpz_clear(part);
    vector v,t;
    init_vec(&v); init_vec(&t); mpz_set_ui(v.a[2],1);
    for(int lo=1;lo<=limit;lo+=WIDTH) {
        int hi=lo+WIDTH;
        if (hi>limit+1) hi=limit+1;
        build(1,lo,hi);
        reduce(&t,&v,tree[1].m);
        descend(1,lo,hi,&t);
        mpz_divexact(mod,mod,tree[1].m);
        step(&t,&tree[1],&v,mod);
        for(int j=0;j<3;j++) mpz_swap(v.a[j],t.a[j]);
        fflush(stdout);
    }
    assert(mpz_cmp_ui(mod,1)==0);
    for(int i=1;i<2*WIDTH/LEAF;i++) {
        mpz_clear(tree[i].m);
        for(int j=0;j<3;j++) clear_vec(&tree[i].r[j]);
    }
    mpz_clear(mod);
    clear_vec(&v); clear_vec(&t); free(comp);
    return ferror(stdout)!=0;
}
