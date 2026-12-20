// Millimetres. Select the half as seen facing the mounted ledge.
half = "left"; // [left,right]
width = 220;
height = 120;
clear_depth = 25;
back = 6;
floor_thickness = 6;
tab_width = 50;
tab_height = 30;
tab_thickness = 4;
outer_inset = 20;
hole_diameter = 6.6;
hole_top_inset = 20;
$fn = 96;
tab_x = half == "left" ? outer_inset : width - outer_inset - tab_width;
difference() {
    union() {
        cube([width, back, height]);
        cube([width, back + clear_depth + tab_thickness, floor_thickness]);
        translate([tab_x, back + clear_depth, 0])
            cube([tab_width, tab_thickness, floor_thickness + tab_height]);
    }
    translate([width/2, -1, height-hole_top_inset])
        rotate([-90,0,0]) cylinder(d=hole_diameter, h=back+2);
}
