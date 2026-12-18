---
title: notes on very long baseline interferometry (very fascinating!)
date: 2026-12-16
---

# notes on very long baseline interferometry

I've been reading up on Very Long Baseline Interferometry (VLBI) lately, mostly because the core engineering workaround behind it is so clever.

Single-dish radio telescopes hit a hard physical wall: if you want sharper angular resolution at a given wavelength, you need a wider dish. Since building a single reflector the size of a continent isn't happening, VLBI takes separate antennas spaced thousands of miles apart and points them at the same radio source at the exact same time.

Because you can't string phase-coherent cables across oceans to link them in real time, each station just records the raw radio signal alongside ultra-precise timestamps from a hydrogen maser atomic clock. Later, you bring those recordings together, correlate them, and measure the tiny arrival-time differences and fringe phases between every pair of stations. With enough baselines and Earth's rotation filling in the gaps, you end up with the angular resolution of an Earth-sized telescope.

The wild part in practice is how small the margin for error is. Across baselines of thousands of kilometers and frequencies in the tens or hundreds of gigahertz, tiny clock drifts or atmospheric delays (e.g., tropospheric water vapor) have potential to completely distort the phase. Pulling clean fringes out of raw noise ends up being a massive signal-processing problem. 

Because those delays depend directly on the exact distance between dishes, the same data also turns into a millimeter-accurate tool for geodesy, astrometry, and tracking Earth's rotation.

I think it's particularly cool how it's being used for GPS. Maybe I'll write about that soon(?)!
