"""Fast fading with the 3GPP EPA and EVA channel models, as TR 36.839 includes it.

TR 36.839 (Table 5.2.4.1) includes fast fading "since it may have a big impact
to low speed UE's handover performance". Its radio link monitoring samples the
wideband CQI "once every 10 ms" and checks Qout on a 200 ms window and Qin on a
100 ms window (section 5.2.1.2); a handover fails in state 3 if the target's
wideband CQI is below Qout "at the end of the handover execution time"
(handover preparation 50 ms, execution 40 ms, Table 5.2.4.1).

Model, with the source of each part:
- Delay profiles: EPA for pedestrians and EVA for vehicles (TS 36.101 Annex
  B.2.1, Tables B.2.1-2 and B.2.1-3, checked on itecspec.com, Rel-19).
  [My choice of pairing: the 3GPP names give the maximum Doppler frequency, as
  in EVA70; at 2.5 GHz, 70 Hz is a speed of 30 km/h, the vehicle speed here.]
- Each tap fades as a Rayleigh process with the classical (Clarke/Jakes)
  Doppler spectrum, maximum Doppler frequency speed / wavelength, made with a
  sum of `SINUSOIDS` sinusoids with random angles and phases (a standard way to
  simulate it; the number of sinusoids is a numerical setting, not a model
  parameter). Every link (user, cell) fades independently.
- Wideband gain of a link at time t: the power of the frequency response
  averaged over the 50 resource blocks of 180 kHz in mobile-env's 9 MHz band,
  G(t) = g(t)^H R g(t) with R[k, l] = mean over the RBs of exp(-j 2 pi f (tau_k - tau_l)).
  Its mean is 1, so fast fading leaves the average received power unchanged.
- Wideband SINR of one 10 ms sample: Eq. 4 with every link's power multiplied
  by its gain. [My choice: the power-averaged wideband SINR stands in for the
  wideband CQI; a CQI mapping (EESM) would need parameters for each modulation
  and coding scheme.]

The process depends only on (seed, user, cell, tap) and time, so runs with a
different CIO, hysteresis or TTT see the same fading.
"""
import numpy as np

FADING_STREAM = 36101
SINUSOIDS = 16
CARRIER_HZ = 2.5e9           # mobile-env's 2500 MHz
WAVELENGTH_M = 299_792_458.0 / CARRIER_HZ
RB_HZ = 180e3
NUM_RB = 50                  # 50 x 180 kHz = 9 MHz, mobile-env's bandwidth
SAMPLE_S = 0.010             # TR 36.839: wideband CQI once every 10 ms

# TS 36.101 Table B.2.1-2 (EPA) and Table B.2.1-3 (EVA): excess delay (ns), relative power (dB)
EPA = ([0, 30, 70, 90, 110, 190, 410], [0.0, -1.0, -2.0, -3.0, -8.0, -17.2, -20.8])
EVA = ([0, 30, 150, 310, 370, 710, 1090, 1730, 2510], [0.0, -1.5, -1.4, -3.6, -0.6, -9.1, -7.0, -12.0, -16.9])
# TR 25.943 Table 5.2, typical urban TUx (20 taps): relative delay (ns), average relative power (dB)
TUX = ([0, 217, 512, 514, 517, 674, 882, 1230, 1287, 1311, 1349, 1533, 1535, 1622, 1818, 1836, 1884, 1943, 2048, 2140],
       [-5.7, -7.6, -10.1, -10.2, -10.2, -11.5, -13.4, -16.3, -16.9, -17.1, -17.4, -19.0, -19.0, -19.8, -21.5, -21.6,
        -22.1, -22.6, -23.5, -24.3])


def _profile(profile):
    delays_ns, powers_db = profile
    tau = np.asarray(delays_ns, dtype=float) * 1e-9
    p = 10.0 ** (np.asarray(powers_db, dtype=float) / 10.0)
    p = p / p.sum()
    f = (np.arange(NUM_RB) - (NUM_RB - 1) / 2.0) * RB_HZ
    phase = np.exp(-2j * np.pi * f[:, None, None] * (tau[None, :, None] - tau[None, None, :]))
    r = phase.mean(axis=0)  # R[k, l]
    return np.sqrt(p), r


class UserFading:
    """The fading of every link of one user, as a function of time."""

    def __init__(self, seed, ue_id, num_cells, speed_mps, vehicle):
        amp, self.r = _profile(EVA if vehicle else EPA)
        rng = np.random.default_rng([FADING_STREAM, seed, ue_id])
        taps = amp.shape[0]
        alpha = rng.uniform(0.0, 2.0 * np.pi, size=(num_cells, taps, SINUSOIDS))
        self.phi = rng.uniform(0.0, 2.0 * np.pi, size=(num_cells, taps, SINUSOIDS))
        doppler = speed_mps / WAVELENGTH_M
        self.omega = 2.0 * np.pi * doppler * np.cos(alpha)
        self.amp = amp[None, :] / np.sqrt(SINUSOIDS)
        self._rotation = {}

    def gains(self, times_s):
        """Wideband power gain of each link at each time: array (len(times_s), num_cells)."""
        t = np.asarray(times_s, dtype=float)[:, None, None, None]
        g = np.exp(1j * (self.omega[None] * t + self.phi[None])).sum(axis=-1) * self.amp[None]
        return self._wideband(g)

    def window_gains(self, step, step_s):
        """`gains(window_times(step, step_s))`, faster: the samples are evenly spaced, so each
        sinusoid at sample k is its value at the first sample turned by k times one sample's phase."""
        n = int(round(step_s / SAMPLE_S))
        if n not in self._rotation:
            self._rotation[n] = np.exp(1j * self.omega[None] * SAMPLE_S * np.arange(n)[:, None, None, None])
        first = np.exp(1j * (self.omega * (step * step_s) + self.phi))
        g = (first[None] * self._rotation[n]).sum(axis=-1) * self.amp[None]
        return self._wideband(g)

    def _wideband(self, g):
        return np.einsum("sck,kl,scl->sc", g.conj(), self.r, g).real


def window_times(step, step_s, samples=None):
    """Times of the 10 ms samples in the step's measurement window [step * step_s, (step + 1) * step_s)."""
    n = int(round(step_s / SAMPLE_S)) if samples is None else samples
    return step * step_s + SAMPLE_S * np.arange(n)


def window_n_eff(speed_mps, profile, n_rx=1, window_s=0.2):
    """Effective number of independent fading samples in the linear mean of a Rayleigh link's power over one
    window of `window_s` (10 ms samples) and the band (the simple fading of `ChannelConfig.window_fading_n_eff`).

    Matching the mean and variance of that average with G ~ Gamma(N, 1/N) (mean 1, variance 1/N) gives
    1/N = V_t V_f / n_rx: V_t is the mean over the sample pairs of J0(2 pi f_d dt)^2 (Jakes Doppler, f_d =
    speed / wavelength), V_f the mean over the resource-block pairs of |R(df)|^2 with R the frequency correlation of
    the delay profile, and n_rx independent receive branches. [Approximation: time and frequency separable.]
    """
    from scipy.special import j0
    t = np.arange(int(round(window_s / SAMPLE_S))) * SAMPLE_S
    v_t = np.mean(j0(2 * np.pi * speed_mps / WAVELENGTH_M * (t[:, None] - t[None, :])) ** 2)
    tau = np.asarray(profile[0], dtype=float) * 1e-9
    p = 10.0 ** (np.asarray(profile[1], dtype=float) / 10.0)
    p = p / p.sum()
    f = np.arange(NUM_RB) * RB_HZ
    r = (p * np.exp(-2j * np.pi * (f[:, None, None] - f[None, :, None]) * tau)).sum(axis=-1)
    v_f = np.mean(np.abs(r) ** 2)
    return float(n_rx / (v_t * v_f))

