# UMi Manhattan-grid (street-corner) path loss: ITU-R M.2135-1 and TR 36.814, verbatim

Written 7 Dec 2026 (R49).
Read on the Mac browser from the official files:
- ITU-R Report M.2135-1 (12/2009), Word file https://www.itu.int/dms_pub/itu-r/opb/rep/R-REP-M.2135-1-2009-MSW-E.docx
  (landing page https://www.itu.int/pub/R-REP-M.2135-1-2009). Equations are Equation.3 WMF objects (media/image20-22.wmf),
  rendered in the container with LibreOffice: `m2135_umi_nlos_manhattan_eq.png`. Figure (media/image29.emf): `m2135_fig8_d1_d2.png`.
- 3GPP TR 36.814 **V9.2.0** (36814-920.zip, newest in the archive), .doc file; the three equations were taken from the
  OfficeArt WMF blips in the Data stream and rendered: `tr36814_umi_nlos_manhattan_eq.png`.
Text is quoted as extracted. "[rendered]" marks a formula read from the rendered equation image.

## Short answers
- The Manhattan NLoS formula is **identical** in M.2135-1 Table A1-2 and TR 36.814 Table B.1.2.1-1 (same constants, same 3 log10(fc) term, same n_j). Rendered images of both are in the folder.
- fc in **GHz**, distances in **m** ("Note: fc is given in GHz and distance in m!").
- PL_LOS in the NLoS formula = the UMi LoS model of the same table (two-piece, with d'BP), evaluated at d_k.
- Shadowing std: LoS 3 dB, NLoS 4 dB (both documents).
- Street width w = 20 m. **No block size and no BS placement on the grid** is given in either document. The evaluation layout for UMi in M.2135-1 Table 8-4 is "Hexagonal grid", ISD 200 m; the Manhattan grid is a path-loss option, not a defined layout. Block size and BS positions would be our choice and must be labelled.
- ITU-R P.1411 corner model: NOT fetched. The ITU page stopped loading in the browser, so I have no verified text. Don't use it until it is opened.

## 1. ITU-R M.2135-1, Table A1-2 "Summary table of the primary module path loss models", UMi rows

Header (verbatim): "Scenario | Path loss (dB) Note: fc is given in GHz and distance in m! | Shadow fading std (dB) | Applicability range, antenna height default values"

UMi LoS (verbatim text cells):
> PL = 22.0 log10(d) + 28.0 + 20 log10(fc)
> PL = 40 log10(d) + 7.8 – 18 log10(h′BS) –18 log10(h′UT) + 2 log10(fc)
> σ = 3 / σ = 3
> 10 m < d < d′BP (1) / d′BP < d < 5 000 m (1) / hBS = 10 m (1), hUT = 1.5 m (1)

UMi NLoS, Manhattan grid layout [rendered, media/image20-22]:
```
PL = min( PL(d1, d2), PL(d2, d1) )
where  PL(dk, dl) = PL_LOS(dk) + 17.9 - 12.5 n_j + 10 n_j log10(dl) + 3 log10(fc)
and    n_j = max(2.8 - 0.0024 dk, 1.84)
```
Text around it (verbatim): "PLLOS: path loss of scenario UMi LoS and k,l ∈ {1,2}."
(The "∈" was dropped by extraction; TR 36.814 has the same sentence.)

UMi NLoS, hexagonal cell layout (verbatim): "PL = 36.7 log10(d) + 22.7 + 26 log10(fc)", σ = 4, "10 m < d < 2 000 m, hBS = 10 m, hUT = 1-2.5 m".

NLoS shadowing and ranges (verbatim): "σ = 4"
> 10 m < d1 + d2 < 5 000 m,
> w/2 < min(d1,d2) (2)
> w = 20 m (street width)
> h′BS = 10 m, hUT = 1.5 m.
> When 0 < min(d1,d2) < w/2 , the LoS PL is applied.

(Note: M.2135-1 writes "h′BS = 10 m" here, with a prime; TR 36.814 writes "hBS = 10 m". Likely a typo in one of them; with hE = 1 m the LoS note gives h′BS = 9 m.)

Notes to Table A1-2 (verbatim):
> (1) Break point distance d′BP = 4 h′BS h′UT fc/c, where fc is the centre frequency (Hz), c = 3.0 × 10^8 m/s is the propagation velocity in free space, and h′BS and h′UT are the effective antenna heights at the BS and the UT, respectively. The effective antenna heights h′BS and h′UT are computed as follows: h′BS = hBS – 1.0 m, h′UT = hUT – 1.0 m where: hBS and hUT are the actual antenna heights, and the effective environment height in urban environments is assumed to be equal to 1.0 m.
> (2) The distances d1 and d2 are defined below in Fig. 12.

(Note (1): fc here is in Hz, but in the formulas fc is in GHz. Note (2) says "Fig. 12", but the figure is printed as "Figure 8", label "Report 2135-08". This is an inconsistency in the Report.)

d1/d2 definition (verbatim, after Table A1-3):
> "The NLoS path loss model for scenario UMi is dependent on two distances, d1 and d2 in the case of the Manhattan grid. These distances are defined with respect to a rectangular street grid, as illustrated in Fig. 12, where the UT is shown moving along a street perpendicular to the street on which the BS is located (the LoS street). d1 is the distance from the BS to the centre of the perpendicular street, and d2 is the distance of the UT along the perpendicular street, measured from the centre of the LoS street."
Figure 8 "Geometry for d1 - d2 path-loss model" (rendered, `m2135_fig8_d1_d2.png`): BS on the horizontal (LoS) street; d1 runs from the BS to the crossing centre; d2 runs from the crossing centre along the vertical street (MS on it), in both directions (+/−).

Table A1-3, UMi LoS probability (verbatim): "PLOS = min (18/d,1) × (1 – exp (–d / 36)) + exp (–d / 36) (for outdoor users only)"

## 2. ITU-R M.2135-1 §1.2.2.1 "Urban micro-cell scenario" (verbatim)

> "In urban micro-cell scenario the height of both the antenna at the BS and that at the UT is assumed to be well below the tops of surrounding buildings. Both antennas are assumed to be outdoors in an area where streets are laid out in a Manhattan-like grid. The streets in the coverage area are classified as “the main street”, where there is LoS from all locations to the BS, with the possible exception of cases in which LoS is temporarily blocked by traffic (e.g., trucks and busses) on the street. Streets that intersect the main street are referred to as perpendicular streets, and those that run parallel to it are referred to as parallel streets. This scenario is defined for both LoS and NLoS cases. Cell shapes are defined by the surrounding buildings, and energy reaches NLoS streets as a result of propagation around corners, through buildings, and between them."
> "The microcellular test environment includes outdoor and outdoor-to-indoor users: In the latter case the users are located indoors and Base Stations outdoors. Therefore the channel model for the micro-cellular test environment contains two parts, the outdoor part and the outdoor-to-indoor part."
> "The channel model for urban micro-cell scenario is called urban micro (UMi)."
§1.2.2 also says the test environment includes "detailed modelling of buildings (e.g., Manhattan grid deployment)" and "Radio access points shall be below rooftop level."

Layout for evaluation, Table 8-4 "Additional parameters for system simulation", Urban micro-cell column (verbatim): "Layout(1): Hexagonal grid", "Inter-site distance: 200 m", "Channel model: Urban micro model (UMi)", "User distribution: Randomly and uniformly distributed over area. 50% users outdoor (pedestrian users) and 50% of users indoors". Note (1): "See § 8.3 for further detail."
No text in M.2135-1 gives a block size, a building size or a BS position on a street grid (searched "block", "street width", "Manhattan", "grid layout"; only the street width w = 20 m and the UMa/SMa W = 20 m appear).

## 3. TR 36.814 V9.2.0, Table B.1.2.1-1 "Summary table of the primary module path loss models", UMi rows

Same structure and same text as M.2135-1. Verbatim cells:
> LOS: "PL = 22.0log10(d) + 28.0 + 20log10(fc)" and "PL = 40log10(d1) + 7.8 – 18log10(h′BS) –18log10(h′UT) + 2log10(fc)", σ = 3 / σ = 3, "10 m < d1 < d′BP 1)", "d′BP < d1 < 5000 m 1)", "hBS = 10 m 1), hUT = 1.5 m 1)"
> NLOS: "Manhattan grid layout:" [three Equation.3 objects, rendered: identical to section 1] "and PLLOS is the path loss of scenario UMi LOS and k,l ∈ {1,2}." "Hexagonal cell layout: PL = 36.7log10(d) + 22.7 + 26log10(fc)", σ = 4 / σ = 4, "10 m < d1 + d2 < 5 000 m, w/2 < min(d1,d2) 2)", "w = 20 m (street width)", "hBS = 10 m, hUT = 1.5 m", "When 0 < min(d1, d2) < w/2 , the LOS PL is applied." "10 m < d < 2 000 m, hBS = 10 m, hUT = 1-2.5 m"
Note 1) (verbatim): "Break point distance d′BP = 4 h′BS h′UT fc/c, where fc is the centre frequency in Hz, c = 3.0×10^8 m/s is the propagation velocity in free space, and h′BS and h′UT are the effective antenna heights at the BS and the UT, respectively. The effective antenna heights h′BS and h′UT are computed as follows: h′BS = hBS – 1.0 m, h′UT = hUT – 1.0 m, where hBS and hUT are the actual antenna heights, and the effective environment height in urban environments is assumed to be equal to 1.0 m."
Note 2): "The distances d1 and d2 are defined below in Figure B.1.2.1-1."
The d1/d2 paragraph is word for word the same as M.2135-1 (with "LOS" for "LoS" and "Figure B.1.2.1-1" for "Fig. 12").
B.1.2.1 also says: "The models can be applied in the frequency range of 2 – 6 GHz and for different antenna heights." (the dash was lost in extraction and is restored)
Table B.1.2.1-2 UMi LoS probability: equation object, rendered: "P_LOS = min(18/d,1)·(1 − exp(−d/36)) + exp(−d/36)" — same as M.2135-1.

Differences between the two: only the prime on h′BS in the NLoS applicability cell (M.2135-1 has it, TR 36.814 does not), the figure numbering, and "LoS"/"LOS". The formulas, constants, σ values and ranges are the same.

## 4. Points to watch (inference, not from the texts)

1. The corner model is a deterministic street-geometry model: at a crossing the NLoS loss jumps as soon as min(d1,d2) > w/2 = 10 m, so a pedestrian turning a corner sees a fast drop of the serving cell. That is the mechanism R49 needs. It is not a shadowing field: the TR keeps σ = 4 dB log-normal SF on top.
2. The model is defined for a UT on a street perpendicular to the BS's LoS street. A UT on a parallel street (two corners away) is outside the stated geometry; M.2135-1 gives no rule for it. Using min over (d1,d2),(d2,d1) on the street graph for that case is our extension and needs a label.
3. Block size, BS positions on the grid, and the street network are not in either text. The only sourced layout is M.2135-1 Table 8-4: hexagonal grid, ISD 200 m, for the UMi evaluation (the Manhattan formula is a path-loss option within it). Any grid we draw is our choice.
4. Our site spacing (27-70 m) vs w = 20 m: with blocks of a few tens of metres, most of the map is within 10 m of a street centre. The w/2 rule then switches many links to LoS. Check the share of NLoS links before expecting corner effects.
5. d′BP at fc = 2 GHz: 4·9·0.5·2e9/3e8 = 120 m (same as TR 38.901), so for our distances the first LoS piece applies.

## 5. ETSI TR 101 112 V3.2.0 (1998-04) = UMTS 30.03 v3.2.0: Manhattan deployment, mobility, decorrelation (verbatim)

Added 7 Dec 2026 ~08:45Z.
Source: the official 3GPP archive copy https://www.3gpp.org/ftp/Specs/archive/30_series/30.03U/3003U-320.zip
(3003_320.doc; cover text "TR 101 112 V3.2.0 (1998-04) Technical Report Universal Mobile Telecommunications System (UMTS); Selection procedures for the choice of radio transmission technologies of the UMTS (UMTS 30.03 version 3.2.0)").
The freecalypso mirror returned 404; the 3GPP copy is the same version. Text read from the Word binary; the two
figures are the embedded pictures' own metafiles, rendered: `umts3003_fig_manhattan_deployment.png`, `umts3003_fig_turn_prob.png`.
Table cells were joined by extraction; I rebuilt them as tables with the cell text unchanged.

### 5.1 B.1.6.4.2 "Outdoor To Indoor and Pedestrian Deployment Model" (verbatim)

> "The physical environment description includes only outdoor users, and is to be used for spectrum efficiency evaluation using system simulations. However in order to evaluate the indoor coverage provided by the outdoor base stations, an additional loss due to building penetration is to be taken into account in the link budget for coverage efficiency evaluation. Coverage figures for both outdoor and penetration should be provided."
> "The specific assumptions about the outdoor physical deployment environment are summarized in Table 1.3.2.2.b below."

Table 1.3.2.2.b: Deployment model physical environment
| Type | Building Penetration Loss/standard Deviation (dB) | Log-Normal Standard Deviation (dB) | Mobile Velocity (km/h) |
|---|---|---|---|
| Outdoor | NA | 10 | 3 |
| Indoor | 12/8 | 12 | 3 |

> "A Manhattan-like structure is also defined for the Outdoor to Indoor and Pedestrian environment to be used together with the three slopes pathloss model being defined in section B.1.2.2. Parameters for this structure are defined in table 1.3.2.2.C and illustrated on Figure 1.3.2.2.A. A default deployment scheme is also proposed with base stations using omnidirectional antennas, and quality statistics should only be collected among cells marked with a T on the figure."

Table 1.3.2.2.C (no caption text in the extracted file; header and row):
| Area | Block size | Street width | Base station - mobile height difference |
|---|---|---|---|
| 6.5 km² | 200 m x 200 m | 30 m | 10 m |

Figure 1.3.2.2.A: "Manhattan-like urban model and deployment scheme" (rendered). What it shows (my reading of the figure, not text):
squares = building blocks (a 11 x 12 block grid is drawn); black dots = base stations, all placed IN the streets, at mid-block
positions between two adjacent blocks (not at crossings); 6 BSs near the centre carry the mark "T". Along a street the dots
repeat about every 4 block pitches, with neighbouring streets shifted, i.e. a staggered pattern. The figure gives no numbers;
any BS spacing read from it is an inference and should be labelled so.

Mobility model (verbatim, same clause):
> "The urban mobility model is highly related to the Manhattan-like structure defined in Figure 1.3.2.2.A. In such a structure, mobiles move along streets and may turn at cross streets with a given probability. Mobile’s position is updated every 5 metres and speed can be changed at each position update according to a given probability. The mobility model is described by the following parameters:"
> Mean speed : 3 km/h
> Minimum speed: 0 km/h
> Standard deviation for speed (normal distribution): 0.3 km/h
> Probability to change speed at position update : 0.2
> Probability to turn at cross street : 0.5
> "The turning probability is illustrated on the figure below :" [figure, rendered: straight on with 1 - TurnProb, left TurnProb / 2, right TurnProb / 2]
> "Mobiles are uniformly distributed in the street and their direction is randomly chosen at initialisation."
> "NOTE: It is pointed out that the Outdoor to Indoor and Pedestrian wideband propagation channel B may not be relevant for the Manhattan structure due to high delay spreads."

So: turns happen only at cross streets, P(turn) = 0.5 split equally left/right (0.25 each), P(straight) = 0.5; no U-turn is drawn. Speed changes are possible at every 5 m position update with probability 0.2, new speed from a normal distribution (mean 3, sd 0.3 km/h, minimum 0).

### 5.2 B.1.4.1.2 "Path Loss Model for Outdoor to Indoor and Pedestrian Test Environment" (verbatim, relevant parts)

> "L = 40 Log10(R) + 30 Log10(f) + 49 ... R is the base station - mobile station separation in kilometres; f is the carrier frequency of 2000 in MHz for UMTS band application."
> "NOTE: L shall in no circumstances be less than free space loss. This model is valid for non-line-of-sight (NLOS) case only and describes worse case propagation. Log-normal shadow fading with a standard deviation of 10 dB for outdoor users and 12 dB for indoor users is assumed. The average building penetration loss is 12 dB with a standard deviation of 8 dB."
> "This model is to be used for coverage efficiency evaluation and simple capacity evaluation. A more detailed model is described hereafter in order to consider line of sight LOS and non line of sight NLOS situations. This model is to be used for spectrum efficiency evaluations in urban environments modelled through a Manhattan-like structure (see section 1.3), in order to properly evaluate the performance of RTTs in microcell situations that will be common in european cities at the time of UMTS deployment."
> "The proposed model is a recursive model, that calculates the path loss as a sum of LOS and NLOS segments. The shortest path along streets between the BS and the MS has to be found within the Manhattan environment."
> "... where dn is the “illusory” distance, λ is the wavelength, n is the number of straight street segments between BS and MS (along the shortest path). The illusory distance is the sum of these street segments and can be obtained by recursively using the expressions [equations] where c is a function of the angle of the street crossing. For a 90 degree street crossing the value c should be set to 0.5. Further, sn-1 is the length in meters of the last segment. A segment is a straight path. The inital values are set according to: k0 is set to 1 and d0 is set to 0. The illusory distance is obtained as the final dn when the last segment has been added."
> "The model is extended to cover the micro cell dual slope behaviour ... Before the break point xbr the slope is 2, after the break point it increases to 4. The break point xbr is set to 300 m. x is the distance from the transmiter to the receiver."
> "To take into account effects of propagation going above roof tops it is also needed to calculate the pathloss according to the shortest geographical distance. This is done by using the commonly known COST Walfish-Ikegami Model and with antennas below roof tops : L = 24 + 45 log(d+20) where d is the shortest physical geographical distance from the transmitter to the receiver in metres."
> "The final pathloss value is the minimum between the path loss value from the propagation through the streets and the path loss based on the shortest geographical distance : Pathloss= min(manhattan pathloss, macro path loss)"
> "NOTE 1 : This pathloss model is valid for microcell coverage only with antenna located below roof top. In case the urban structure would be covered by macrocells, the former pathloss model should be used."
(The recursive-model equations are Equation.2 objects; not rendered, since you use the M.2135-1 formula. Ask if you want them.)
Note: B.1.6.4.2 points to "the three slopes pathloss model being defined in section B.1.2.2", while the model above is in B.1.4.1.2; this cross-reference mismatch is in the TR.

### 5.3 B.1.4.1.4 "Decorrelation Length of the Long-term Fading" (verbatim)

> "The long-term (Log-Normal) fading in the logarithmic scale around the mean path loss L dB is characterized by a Gaussian distribution with zero mean and standard deviation. Due to the slow fading process versus distance Δx, adjacent fading values are correlated. Its normalized autocorrelation function R(Δx) can be described with sufficient accuracy by an exponential function. [equation] with the decorrelation length dcor, which is dependent on the environment. This concept can be applied in the vehicular test environment with a decorrelation length of 20 metres."
> "Although the evaluation of decorrelation length may not be fully valid in the Outdoor to Indoor and Pedestrian environment, this concept is still to be applied with a decorrelation length of 5 metres. This ensures that all systems are evaluated using the same shadowing model. For the indoor environment, a decorrelation length of 5 meters should be used."
Confirmed: 5 m for Outdoor to Indoor and Pedestrian (with the text's own caveat "may not be fully valid").

### 5.4 Points to watch (inference)
1. Units mix: 30.03 is a 1998 UMTS evaluation text (2 GHz, sigma 10 dB, dcor 5 m). Pairing its geometry and mobility with the M.2135-1 UMi formula (sigma 4 dB NLoS, w = 20 m) is a combination of sources; say so. 30.03's street width is 30 m, M.2135-1's w is 20 m; pick one and name it.
2. Block 200 m x 200 m with mid-block BSs about 4 pitches apart is far larger than our 27-70 m layout. Using 30.03 values means a different scale (as with the cars question); a scaled-down grid is our choice.
3. The 30.03 mobility (P(turn) 0.5, position update 5 m, speed N(3, 0.3) km/h with p 0.2) is the sourced pedestrian Manhattan mobility. (From general knowledge, not checked tonight: this text is often cited as the origin of the "Manhattan mobility model".)
