// LEGO 11380 road bike: first-fit axle support prototype, dimensions in mm.
// Layout only: do not print as a finished stand. Axle contacts and tie joints are unvalidated.
// Set part to "assembly" for preview, or "support" / "tie" for export.
part = "assembly";
wheelbase = 360;                 // 45 LEGO pitches; verify on built model
wheel_diameter = 241;
tire_width = 12;
axle_height = 127;               // gives 6.5 mm wheel-to-table clearance
front_support_offset = 34;       // photo estimate: ~68 mm between front contacts
rear_support_offset = 48;        // photo estimate: ~96 mm between rear contacts
notch_width = 8;                 // printed gauge fits all four axle ends with slight play
notch_depth = 8;
foot_length = 78;
foot_width = 28;
foot_thickness = 8;
upright_width = 20;
upright_thickness = 14;
tie_length = wheelbase - foot_length;
tie_width = 16;
tie_thickness = 8;
$fn = 32;

// A wide foot and a triangular web keep each open saddle from flexing.
module support() {
    union() {
        cube([foot_length, foot_width, foot_thickness], center=false);
        translate([(foot_length-upright_width)/2,(foot_width-upright_thickness)/2,foot_thickness])
            difference() {
                cube([upright_width,upright_thickness,axle_height-foot_thickness]);
                translate([(upright_width-notch_width)/2,-1,axle_height-foot_thickness-notch_depth])
                    cube([notch_width,upright_thickness+2,notch_depth+1]);
            }
        // Web on the outer side, clear of the wheel and cranks.
        translate([foot_length/2-30,foot_width/2-3,foot_thickness])
            rotate([90,0,0]) linear_extrude(height=6)
                polygon([[0,0],[60,0],[30,axle_height-foot_thickness-13]]);
    }
}
module tie() { cube([tie_length,tie_width,tie_thickness]); }

if (part == "support") support();
else if (part == "tie") tie();
else if (part == "assembly") {
    for (x=[0,wheelbase])
        for (y=[-(x==0 ? rear_support_offset : front_support_offset),
                 (x==0 ? rear_support_offset : front_support_offset)])
            translate([x-foot_length/2,y-foot_width/2,0]) support();
    // Tie bars remain placeholders: rear and front lateral positions differ.
    // These bars DO NOT connect to the front supports; redesign before print.
    for (y=[-rear_support_offset,rear_support_offset])
        translate([foot_length/2,y-tie_width/2,0]) tie();
    // Reference tires, not part of the printable model.
    for (x=[0,wheelbase])
        %translate([x,0,axle_height]) rotate([90,0,0])
            cylinder(d=wheel_diameter,h=tire_width,center=true);
}
