# Beam Deflection Calculator

*README drafted with AI assistance, edited by me.*

A simple Python tool that calculates and visualizes how much a beam bends
(deflects) when a load is placed on it.

## What it does

Given a beam's length, material, a load (weight), and where that load is
placed, the program:
- Calculates the maximum deflection (how much the beam sags) in millimeters
- Plots the full deflection curve along the length of the beam and saves it
  as an image

This models a **simply supported beam** (supported at both ends, like a
shelf resting on two brackets) with a **single point load** somewhere along
its length — one of the most common cases in mechanical and structural
engineering.

## Why I built this

I'm interested in mechanical engineering and wanted to apply basic beam
theory in a hands-on way, rather than just studying the formulas on paper.
This project let me practice translating an engineering formula into
working code, and visualize the physical result.

## How to run it

1. Install the required libraries:

   pip install matplotlib numpy

2. Run the program:

   python main.py

3. Enter the beam length, material, load, and load position when prompted.
4. The deflection result prints in the terminal, and a graph is saved as
   deflection_curve.png.

## Example

enter beam length: 2
enter beam material steel/wood/aluminum: wood
enter load weight (Newtons): 500
enter load position (meters from left end): 1
deflection: 1.42 mm
Graph saved as deflection_curve.png

## What I learned

- How to apply a real engineering formula (beam deflection theory) in code
- That material stiffness (E) has a huge effect on deflection — the same
  load and beam shape bends about 18x more in wood than in steel
- Basic input validation (checking the load position is actually on the
  beam, handling invalid material names)
- How to generate and save a plot with matplotlib

## Possible improvements

- Support multiple loads on the same beam
- Let the user choose the beam's cross-section shape (currently fixed)
- Add a cantilever beam option (supported at only one end)
