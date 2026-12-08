# From Simulation to Reality: A Survey of Visual Perception for Generalizable and Adaptive Embodied Agents

**Sai Santosh Malladi**  
Department of Intelligent Systems and Robotics  
University of West Florida  
CAP 6606 | Fall 2026

## Overview

This repository accompanies my survey on visual perception for simulation-to-reality (sim-to-real) transfer in embodied agents. The survey focuses on perceptual representations and transfer mechanisms that support generalization and adaptation in robotic manipulation, navigation, and locomotion.

The literature collection consists of 28 primary research studies and four supporting surveys. The primary studies are organized according to the methodological taxonomy developed in the paper.

## Methodological Taxonomy

Visual sim-to-real approaches are categorized into six methodological families based on their principal transfer mechanisms.

| Methodological family | Research focus | Studies |
|---|---|---:|
| A. Visual Domain Randomization | Variability in synthetic visual observations | 5 |
| B. Visual Domain Adaptation | Cross-domain image and feature alignment | 6 |
| C. Transferable Visual Representations | Transferable perceptual and geometric features | 6 |
| D. Realistic and Generative Simulation | Scene reconstruction, rendering, and synthetic data generation | 7 |
| E. Adaptive Visual Perception | Target-domain and continual adaptation | 3 |
| F. Mixed-Domain Learning | Joint learning from simulated and real-world data | 1 |
| **Total** | | **28** |

These categories are not mutually exclusive. Studies combining multiple transfer mechanisms are classified according to their dominant methodological contribution.

## Repository Structure

The reference directories follow the methodological taxonomy presented in Section 3 of the survey.

| Directory | Corresponding manuscript section |
|---|---|
| [01_Visual_Domain_Randomization](01_Visual_Domain_Randomization/) | Section 3.1 |
| [02_Visual_Domain_Adaptation](02_Visual_Domain_Adaptation/) | Section 3.2 |
| [03_Transferable_Visual_Representations](03_Transferable_Visual_Representations/) | Section 3.3 |
| [04_Realistic_and_Generative_Simulation](04_Realistic_and_Generative_Simulation/) | Section 3.4 |
| [05_Adaptive_Visual_Perception](05_Adaptive_Visual_Perception/) | Section 3.5 |
| [06_Mixed_Domain_Learning](06_Mixed_Domain_Learning/) | Section 3.6 |
| [07_Supporting_Surveys](07_Supporting_Surveys/) | Sections 1 and 2 |

Each directory contains the associated bibliographic references and links to their original publications. The supporting surveys are organized separately from the primary research studies.

The complete bibliography of all 32 cited works is available in [references.bib](references.bib).

## Comparative Analysis and Figure Generation

The comparative analysis examines the methodological families in terms of perceptual representations, transfer mechanisms, real-world data requirements, generalization, and adaptation.

Evidence extracted from the selected literature was organized into structured datasets containing documented capabilities and open research challenges. These records were aggregated according to the methodological families and used as inputs to the Python figure generation scripts.

The supporting analysis materials are organized as follows:

| Directory | Contents |
|---|---|
| [data/](data/) | Literature-derived evidence records and aggregated datasets |
| [scripts/](scripts/) | Python scripts used to generate the survey figures |
| [figures/](figures/) | Generated visualizations presented in the manuscript |

The generated figures correspond to three components of the survey:

- **Figure 1 — Methodological Taxonomy:** Classification of visual sim-to-real transfer approaches into six methodological families.
- **Figure 2 — Research Coverage:** Distribution of documented generalization and adaptation capabilities across methodological families.
- **Figure 3 — Open Research Challenges:** Distribution of documented research challenges across methodological families.

The datasets and scripts are included to provide transparency in the comparative analysis and support reproducibility of the visualizations. The aggregated distributions reflect documented evidence within the selected literature rather than exhaustive research coverage or relative methodological effectiveness.

## Publication Access

References are linked to their original publisher records, DOIs, or publicly accessible preprints. Copyright remains with the respective rights holders.
