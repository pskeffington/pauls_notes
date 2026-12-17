# AC-05 — Scientific storyboard and evidence crosswalk

Scope: one illustrative ductal breast carcinoma trajectory, not a universal sequence, clinical image, diagnostic tool or calibrated biological clock.

| Time | SVG group | Visual specification | Evidence |
|---|---|---|---|
| 0–3 s | normal-duct | Open lumen, polarized luminal epithelial ring, outer myoepithelial cells and separate basement membrane; collagenous surrounding stroma. | S6 Figs. 1, 3 and 5, S7 §2, S8 Fig. 1A |
| 3–6 s | atypia | Localized atypical epithelial population; subtle nuclear and organizational changes; no visible mutation claim. | S1 Fig. 1, S9 Fig. 2 |
| 6–10 s | expansion | Increasing intraductal occupancy with illustrative subpopulations; preserve external boundary. Colors do not encode measured genotypes. | S1 Fig. 1; S3 highlights, S9 Fig. 2 |
| 10–13 s | in-situ | Extensive intraductal proliferation, retained basement membrane; myoepithelial layer may be heterogeneous. | S1, S3 introduction, S10 |
| 13–17 s | invasion | Localized boundary discontinuity with epithelial clusters extending into stroma; fibroblasts and immune cells already present, with altered spatial organization. | S2, S4, S5, S11 |
| 17–22 s | analysis | Mint exterior contours and a proximity graph over the invasive focus. | Design convention, not empirical claim |
| 22–24 s | reset | Fade to neutral background then restart; never reverse biological growth. | Design convention |

## Sources
- S1: Ductal Carcinoma In Situ: Current Concepts in Biology, Imaging, and Treatment. https://pmc.ncbi.nlm.nih.gov/articles/PMC6735611/ — Figure 1, histologic spectrum.
- S2: Hu et al. (2008). Regulation of in situ to invasive breast carcinoma transition. Cancer Cell 13:394–406. https://doi.org/10.1016/j.ccr.2008.03.007 — primary experimental study; fibroblast and myoepithelial roles in model systems.
- S3: Cowell et al. (2013). Progression from ductal carcinoma in situ to invasive breast cancer: revisited. Molecular Oncology 7:859–869. https://doi.org/10.1016/j.molonc.2013.07.005 — non-obligate progression and heterogeneity.
- S4: Hayward et al. (2022). Mechanostimulation of breast myoepithelial cells induces functional changes associated with DCIS progression to invasion. npj Breast Cancer 8:109. https://doi.org/10.1038/s41523-022-00464-4 — primary human tissue and model evidence; not proof of universal mechanism.
- S5: Ductal Carcinoma In Situ of Breast: From Molecular Etiology to Therapeutic Management. https://pmc.ncbi.nlm.nih.gov/articles/PMC8962444/ — myoepithelial differentiation and microenvironment sections.
- S6. Thi et al. (2024). [Comprehensive identification, isolation, and culture of human breast cell types](https://pmc.ncbi.nlm.nih.gov/articles/PMC11459906/). *J Biol Chem* 300, 107637. [DOI](https://doi.org/10.1016/j.jbc.2024.107637). Human tissue images show the two epithelial populations and collagenous stroma in Fig. 1, basement membranes in Fig. 3 and three-dimensional duct organization in Fig. 5.
- S7. Weigelt and Bissell (2008). [Unraveling the microenvironmental influences on the normal mammary gland and breast cancer](https://pmc.ncbi.nlm.nih.gov/articles/PMC2548304/). *Semin Cancer Biol* 18, 311–321. [DOI](https://doi.org/10.1016/j.semcancer.2008.03.013). Section 2 describes luminal polarity, the outer myoepithelial layer and separation from stroma by the basement membrane.
- S8. Place, Huh and Polyak (2011). [The microenvironment in breast cancer progression: biology and implications for treatment](https://pmc.ncbi.nlm.nih.gov/articles/PMC3326543/). *Breast Cancer Res* 13, 227. [DOI](https://doi.org/10.1186/bcr2912). Figure 1A places fibroblasts and immune cells in the normal periductal stroma.
- S9. [Atypical ductal hyperplasia: update on diagnosis, management, and molecular landscape](https://pmc.ncbi.nlm.nih.gov/articles/PMC5932853/). The definition and Figure 2 inform the limited duct involvement, relatively uniform nuclei and secondary opening. The drawing does not establish a diagnostic threshold.
- S10. Sanati S. [Morphologic and Molecular Features of Breast Ductal Carcinoma in Situ](https://doi.org/10.1016/j.ajpath.2018.07.031). *Am J Pathol*. 2019, 189(5), 946–955. The description of cribriform architecture informs the round secondary spaces and orientation of nearby cells.
- S11. [From ductal carcinoma in situ to invasive breast cancer](https://pmc.ncbi.nlm.nih.gov/articles/PMC11664872/). See the section on cellular composition of DCIS stroma and Figure 1 for immune cells in the preinvasive setting and the role of the ductal boundary.

## Construction constraints
Use a common coordinate system and stable duct boundary across stages. Separate lumen, epithelium, myoepithelium, basement membrane, stroma, atypical cells, invasive cells and analytical overlays into editable groups. Do not depict all atypia as malignant or imply all DCIS progresses. Boundary loss alone is not a diagnostic test. Do not present the existing avascular spheroid as a histologic duct or mandatory invasive architecture. Keep typography fixed. No metastasis or molecular subtype inference. Preserve existing cover until acceptance.

## Opening frame

The [AC-06 proof](evolution/normal-duct-proof.png) uses a transverse section of a single duct. Pale apical edges face the lumen. Coral marks myoepithelial cells and the thin cream outline marks the basement membrane. Elongated and round symbols outside the duct represent fibroblasts and immune cells, respectively. The drawing simplifies the three-dimensional architecture, exaggerates membrane thickness for legibility and omits vessels and fat. Cell counts, dimensions, spacing and color are artistic choices. No tissue image was traced.

## Localized change and expansion

[Compare three frames](evolution/intraductal-proof.png). Hide both new layers in [the editable study](evolution/intraductal.svg) to see the normal duct. Enable `atypia` for the first focal change, then add `expansion` for partial filling. Four existing cells retain their outlines while their nuclear proportions change. Four new cells appear next to them, followed by 23 more around a small secondary space. These counts are design choices. Gold tracks the focus through this imagined sequence. Shading illustrates variation within the focus and cannot identify a clone, mutation or clinical outcome.

## In situ disease

[Compare the first four frames](evolution/in-situ-proof.png). The [10–13 second study](evolution/in-situ.svg) illustrates one cribriform pattern of ductal carcinoma in situ (DCIS). The expanding epithelium surrounds round openings. The original focus stays visible and the myoepithelial layer and basement membrane remain intact. Five openings and the fixed duct outline are drawing choices. Neither the number of openings nor the amount of filling establishes a diagnosis. DCIS can have other architectures and may never become invasive.

Keep `atypia` and `expansion` visible over the `in-situ` layer. Hiding only `in-situ` restores the AC-07 composition. The next frame must introduce any boundary change separately.

## Localized invasion

[Compare the two frames and enlarged interface](evolution/invasion-proof.png). In the [13–17 second study](evolution/invasion.svg), follow the cream boundary to the lower right. A gold epithelial cluster extends beyond a short interruption in both the basement membrane and coral myoepithelial layer. Fibroblasts, immune cells and fibers are present before invasion. The local changes in position and density are illustrative. Neither a boundary gap alone nor stromal cell counts establish invasion. The sequence does not predict whether a particular lesion will progress.

Use the separate AC-08 source for the intact frame. AC-09 combines the `focal-opening` clip on both boundary layers, the `invasion` group, two repositioned stromal cells and the `periductal-response` group. Switch these changes together during animation.

## Computational overlay

[Compare AC-09 and AC-10](evolution/analysis-proof.png). Toggle the [analysis layer](evolution/analysis.svg) to alternate between the tissue drawing and the overlay. During seconds 17–22 the tissue stays fixed. Reveal the exterior curves, then the centers and links.

| Editable group | Drawing rule |
| --- | --- |
| `illustrative-contours` | Sample the underlying duct outline and the 12 added cell perimeters. Compute nearest-point distances on a one-unit grid. Keep the outer loop at 7, 13, 20, 28 and 37 SVG units and smooth each for display. |
| `nucleus-centers` | Place a mint dot at the center of each of the 12 illustrated nuclei in the invasive focus. |
| `proximity-links` | Join pairs at most 23 SVG units apart, giving 16 undirected links. |

The offsets and threshold are artistic choices in a 600 × 900 drawing. The curves describe the illustration only. They carry no clinical margin, density, oxygen or prognostic interpretation. Proximity does not establish physical contact, signaling or lineage. No patient data enter this overlay.

## Review
Source records and relevant excerpts inspected 2026-12-17. Independent oncology review and rendered morphology validation pending. This document establishes construction constraints, not clinical validation.
