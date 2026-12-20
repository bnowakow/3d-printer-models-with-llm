// Dimensions in millimetres. Wall is the Y=0 face.
width = 220;
height = 180;
back = 6;
floor_thickness = 6;
book_clearance = 45;
lip_height = 40; // Above the shelf floor
lip_thickness = 4;
hole_diameter = 6.6;
side_inset = 32;
top_inset = 25;
$fn = 96;

difference() {
    union() {
        cube([width, back, height]);
        cube([width, back + book_clearance + lip_thickness, floor_thickness]);
        translate([0, back + book_clearance, 0])
            cube([width, lip_thickness, floor_thickness + lip_height]);
    }
    for (x = [side_inset, width - side_inset])
        translate([x, -1, height - top_inset])
            rotate([-90, 0, 0]) cylinder(h = back + 2, d = hole_diameter);
}
