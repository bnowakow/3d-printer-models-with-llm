// Shallow version of ledge-a1-deep. Dimensions in millimetres.
// Original hole centres are 139 mm apart; this version centres them on 210 mm.
width = 210;
height = 120;
clear_depth = 25;
back = 6;
floor_thickness = 6;
tab_width = 21.666667;
tab_height = 30;
tab_thickness = 4;
outer_inset = 4.333333;
hole_diameter = 6.6;
hole_top_inset = 20;
hole_spacing = 139;
$fn = 96;

rotate([0, 0, 45])
difference() {
    union() {
        cube([width, back, height]);
        cube([width, back + clear_depth + tab_thickness, floor_thickness]);
        for (tab_x = [outer_inset, width - outer_inset - tab_width])
            translate([tab_x, back + clear_depth, 0])
                cube([tab_width, tab_thickness, floor_thickness + tab_height]);
    }
    for (hole_x = [(width - hole_spacing)/2, (width + hole_spacing)/2])
        translate([hole_x, -1, height - hole_top_inset])
            rotate([-90, 0, 0]) cylinder(d=hole_diameter, h=back+2);
}
