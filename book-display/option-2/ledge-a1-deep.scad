// One-piece ledge, dimensions in millimetres.
width = 278;
height = 120;
clear_depth = 62.5;
back = 6;
floor_thickness = 6;
tab_width = 50;
tab_height = 30;
tab_thickness = 4;
outer_inset = 10;
hole_diameter = 6.6;
hole_top_inset = 20;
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
    for (hole_x = [width/4, 3*width/4])
        translate([hole_x, -1, height-hole_top_inset])
        rotate([-90,0,0]) cylinder(d=hole_diameter, h=back+2);
}
