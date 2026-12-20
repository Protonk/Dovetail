# Whose zero is it?

A colleague gives you two branch currents, $5$ and $4j$ amperes. They ask for the squared magnitude of the total. You add and get 41.

Both currents are right. The answer is nine.

## Two ways to get to five

We use a single sinusoidal frequency, RMS phasors, $j^2=-1$, and currents directed into the loads. In the clock used by the lab, a phasor $X$ stands for the real signal $\sqrt2\,\Re(Xe^{j\omega t})$. Put

$$
V=72+96j=120u,\qquad
u=\frac{3+4j}{5},\qquad
Z_1=\frac{24}{5}(3+4j)=24u.
$$

Voltage is in volts, impedance in ohms. We want $I_1=V/Z_1$. In polar form the voltage and impedance have the same argument $\alpha$. We can subtract the two angles without ever evaluating either one.

$$
I_1=\frac{120}{24}e^{j(\alpha-\alpha)}=5 .
$$

Suppose we came back to rectangular coordinates before doing the division. We still owe the division. Multiply the numerator and denominator by the conjugate of the denominator,

$$
I_1=\frac{(72+96j)(72-96j)}{(72+96j)(72-96j)/5}=5 .
$$

We can finish in either system. We might even spot the common factor before starting the multiplication. The number five carries the phase of the current relative to the lab clock. It says nothing by itself about the phase of the voltage.

## What was unfinished?

The second impedance is $Z_2=-30j$. The colleague who calculated its current set the **voltage** angle to zero. In that frame $V'=120$ and $I'_2=120/(-30j)=4j$.

We have a legal change of coordinates for any phasor, $X'=\bar u X$. We still have to apply it to the **other** current before adding. Or rotate the second current back. Try both.

| Quantity | Lab clock | Voltage at zero |
|---|---:|---:|
| Voltage | $72+96j$ | $120$ |
| First current | $5$ | $3-4j$ |
| Second current | $-16/5+12j/5$ | $4j$ |
| Total | $9/5+12j/5$ | $3$ |
| Squared magnitude of total | $9$ | $9$ |

The 41 came from adding across columns. Converting a phasor from polar to rectangular form keeps its direction, modulo whole turns. At zero no direction is needed. Choosing a different reference for each entry and dropping the references loses their relation.

What licenses us to discard the lab clock altogether? For any **common** rotation $r$ with $|r|=1$,

$$
|rI_1+rI_2|^2=|I_1+I_2|^2,\qquad
(rV)\overline{(rI_1)}=V\overline{I_1}.
$$

The sum keeps the common rotation. Taking its magnitude removes it. In the product the rotation cancels directly. We can work in the voltage frame from the beginning if every future instruction can also be expressed in it.

## A report that actually loses an angle

Now let the first load have either $Z_1$ or its conjugate. Before connecting the second branch, report the real power $P$ and the squared current magnitude. Use complex power $S=V\overline I=P+jQ$. With this convention a current lagging the voltage has positive $Q$ in the example.

| First current in voltage frame | $P$ in W | $Q$ in var | Squared magnitude | After adding $4j$ |
|---|---:|---:|---:|---:|
| $3-4j$ | 360 | 480 | 25 | 9 |
| $3+4j$ | 360 | $-480$ | 25 | 73 |

Even with the voltage magnitude known, the report $(360,25)$ leaves the two cases together. It also fixes the power factor magnitude at $3/5$. A sign is missing.

Exactly which further branch asks for it? Write the alternatives as $x\pm jy$ and the added current as $a+jb$, all in one frame. The difference of the two squared totals is

$$
(x+a)^2+(y+b)^2-\big((x+a)^2+(-y+b)^2\big)=4by.
$$

It is the [northward step](forget-an-angle.md) again. A purely in-phase extension can use the report. An extension with a nonzero quadrature component separates this pair. For the same fixed voltage, the **total real power** after either extension remains the same in both cases.

~~~sh
python3 -B experiments/angle.py --branch 0
python3 -B experiments/angle.py --branch 4
python3 -B experiments/angle.py --branch -4
~~~

[`Client.AfterReading.branch`](../clients/Client/AfterReading.lean) checks the integer contrast. The [experiment](../experiments/angle.py) computes both currents by division in the original frame. The [tests](../experiments/test_angle.py) also change the clock and check the result in the other frame.

## Can we recover the waveform from complex power?

In [Neil Cotter's tutorial](https://ctools.ece.utah.edu/PowerElectronics/ACpwr/PwrAC_Tutor.pdf) [COTTER@1] the author moves the time origin so that the current angle is zero. Keep that choice in view when you reach the last line on [COTTER@2].

Multiplying the two real signals gives

$$
p(t)=\Re(V\overline I)+\Re(VI e^{2j\omega t}).
$$

The second product has **no conjugate**. In Cotter's clock $I$ is real, so both products equal $S$. Given the frequency, we have the waveform in that clock.

Go back to the lab. With $(V,I)=(72+96j,5)$ the instantaneous power at time zero is $2\cdot72\cdot5=720$ watts. Multiply both phasors by $j$. Complex power is unchanged, but the current at the same lab instant is now zero.

We can tell someone the waveform relative to a current peak. To place the whole waveform on the lab clock we still need the alignment. In this example, specifying the time of a current peak modulo half a cycle suffices.

[Who needs the angle in the rank argument?](orthogonality.md) · [Frozen inputs](../reports/third-direction/angle-inputs.md) · [Both original runs](../reports/third-direction/turns-first.txt)
