#!/usr/bin/env python3
"""Parametric OpenSCAD / CadQuery STL generator for OpenSwing 3.50-inch round LED clips & end-caps."""
import math

def generate_openscad_files():
    scad_clip = '''// OpenSwing 3.50" (88.9mm) Round Tube Snap-On LED Channel Clip (Print in ASA/PETG)
tube_od = 88.9;
wall = 3.2;
width = 18.0;
channel_w = 12.4;
channel_h = 10.2;

difference() {
    union() {
        cylinder(h=width, d=tube_od + 2*wall, $fn=96);
        translate([-(channel_w+4)/2, tube_od/2, 0])
            cube([channel_w+4, channel_h+2.5, width]);
    }
    translate([0,0,-1]) cylinder(h=width+2, d=tube_od, $fn=96);
    translate([-tube_od, -tube_od - 12, -1]) cube([tube_od*2, tube_od, width+2]);
    translate([-channel_w/2, tube_od/2 + 0.5, -1]) cube([channel_w, channel_h, width+2]);
}
'''
    with open("led_clip_3_5in.scad", "w") as f:
        f.write(scad_clip)
    print("Generated led_clip_3_5in.scad (open in OpenSCAD and press F6 -> Export STL)")

if __name__ == "__main__":
    generate_openscad_files()
