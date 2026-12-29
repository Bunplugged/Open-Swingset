# OSH Cut MCP Server Prompt (v7 — Unified 3.50" Round Architecture)

Connect your AI agent to `https://app.oshcut.com/api/mcp` and paste this prompt:

```text
Use the OSH Cut MCP server to design, DFM-check, and quote the OpenSwing v7 modular swing set.

CRITICAL CONSTRAINTS:
1. Every part must be strictly under 59.5 inches (1,511 mm) unfolded length and under 50 lbs for OSH Cut automated in-house powder coating and parcel shipping.
2. Zero welding: use CNC-bent brackets, tube-laser copes, and M12 PEM self-clinching nuts.
3. All structural round tubes use 3.50" OD x 0.120" wall A513/1020 DOM steel; internal telescoping splice tubes use 3.25" OD x 0.120" wall (0.010" slip fit).
4. All sheet metal brackets use 3/16" (0.1875") HRPO steel (or 1/4" for Pro tier) on one sheet thickness for nesting amortization.

GENERATE THESE PARTS IN THE CART (QTY 1 SET):
1. Top_Beam_Half (Qty 2): 3.50" OD x 0.120" wall round tube, 59.5" long. Vertical 13.0mm through-holes at 28.0" and 48.0" from outer end; horizontal neutral-axis 13.0mm holes at 2.0" and 6.0" from inner splice end; 2x 13.0mm apex lock holes at 3.0" and 6.0" from outer end.
2. Center_Splice_Insert (Qty 1): 3.25" OD x 0.120" wall round tube, 22.0" long (raw finish). 4x horizontal 13.0mm holes at 5.0", 9.0", 13.0", 17.0"; 1x vertical 13.0mm hole at 11.0".
3. Upper_Steel_Leg (Qty 4, Tier 2/3): 3.50" OD x 0.120" wall round tube, 58.0" long, 2x perpendicular 13.0mm splice holes at 2.5" and 6.5" from bottom.
4. Lower_Steel_Leg (Qty 4, Tier 2/3): 3.50" OD x 0.120" wall round tube, 38.0" long (or 56.0" for direct-bury), 2x splice holes at top, 2x boot holes at bottom.
5. Leg_Splice_Insert (Qty 4): 3.25" OD x 0.120" wall round tube, 18.0" long (raw finish), 4x perpendicular 13.0mm holes.
6. Horizontal_Spreader (Qty 2): 2.00" OD x 0.120" wall round tube, 44.0" long, double fishmouth coped for 3.50" OD legs.
7. Universal_Symmetric_Apex_Hub (Qty 2): CNC-bent 3/16" HRPO wrap-around pass-through saddle for 3.50" OD top beam with two 14-degree downward leg pockets (4.00" square for wood Tier 1 or 3.75" round for steel Tier 2) and symmetric 4-bolt (110x110mm pitch) end flanges with pressed M12 PEM nuts.
8. Apex_End_Cap_Flange (Qty 2): Laser-cut 3/16" HRPO 6.0" x 6.0" plate closing the outer port of the Universal Apex Hub (removable for daisy-chaining bays or slide towers).
9. Double_Shear_Clevis_Hanger (Qty 5): CNC-bent 3/16" HRPO Omega collar for 3.50" OD pipe with two downward ears (1.25" gap, 14.0mm clevis pin holes). Station 3 center collar wraps the center beam seam with 4x horizontal splice holes.
10. Elevated_14Deg_Boot_Footplate (Qty 4): CNC-bent 3/16" HRPO boot with 14-degree base tilt, 1.5" internal drainage standoff shelf (for wood legs), 2x 14.0mm concrete anchor holes, and 1x side turf-auger tab.
11. Dual_Purpose_H_Bracket_Tubes (Optional Add-On): 2x 18.0" and 1x 20.0" tubes (1.25" OD x 0.120" wall) with 14.0mm end clevis holes for 2-Person Glider, Dual Trapeze, Boat Swing, and Log Swing.

Apply matte black in-house powder coat to all parts except internal splice inserts (#2 and #5). Run DFM checks and quote Qty 1 and Qty 10 sets.
```
