// Split version of the 210 x 35 mm ledge for the 180 x 180 mm A1 mini bed.
// Render each part separately by changing `part` to "left", "right", or "pin".
// Three blind rectangular sockets in the mating faces accept 19 mm pins:
// two in the upright back and one in the horizontal shelf.
// Apply CA inside the sockets and along the center joint before assembly.
part = "left";
width = 210;
height = 120;
back = 6;
clear_depth = 25;
tab_thickness = 4;
floor_thickness = 6;
front_tab_width = 21.666667;
front_tab_height = 30;
outer_inset = 4.333333;
hole_spacing = 139;
hole_diameter = 6.6;
$fn = 96;

module ledge() {
    difference() {
        union() {
            cube([width, back, height]);
            cube([width, back + clear_depth + tab_thickness, floor_thickness]);
            for (x = [outer_inset, width - outer_inset - front_tab_width])
                translate([x, back + clear_depth, 0])
                    cube([front_tab_width, tab_thickness, floor_thickness + front_tab_height]);
        }
        for (x = [(width-hole_spacing)/2, (width+hole_spacing)/2])
            translate([x, -1, height-20]) rotate([-90, 0, 0])
                cylinder(d=hole_diameter, h=back+2);
        // A 10 mm deep blind socket in each half at the center joint.
        for (z = [40, 80])
            translate([95, 1.2, z]) cube([20, 3.6, 10]);
        translate([95, 14, 1.2]) cube([20, 10, 3.6]);
    }
}

if (part == "left")
    intersection() { ledge(); cube([105, 35, height]); }
else if (part == "right")
    translate([-105, 0, 0]) intersection() {
        ledge(); translate([105, 0, 0]) cube([105, 35, height]);
    }
else if (part == "pin") cube([19, 3.2, 9.6]);
