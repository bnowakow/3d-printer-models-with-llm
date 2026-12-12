// Display stand for LEGO 11206. Dimensions are in millimeters.
// LEGO instructions p. 39: the axles span eight 8 mm pin-hole pitches.
// BrickLink 58090: both tires are nominally 30.4 mm in diameter and 14 mm wide.

/* [Motorcycle] */
wheelbase = 64;
tire_diameter = 30.4;
tire_width = 14;

/* [Fit] */
// Gap on each side of the tire at the narrowest part of the cradle.
side_clearance = 0.6;
// Length of the flat at the bottom of each cradle, measured along the bike.
seat_flat_length = 1.4;

/* [Stand] */
base_width = 50;
base_thickness = 3.8;
cradle_depth = 6.4;

/* [Preview] */
// Show the tires as reference geometry in F5 preview.
show_tires = false;

/* [Hidden] */
$fn = 48;
seat_recess = 0.2;
seat_height = base_thickness - seat_recess;
stand_height = seat_height + cradle_depth;
seat_radius = tire_diameter / 2 + 0.45;
channel_half_width = tire_width / 2 + side_clearance;
entry_flare = 1.2;
cradle_bevel = 0.9;
base_bottom_bevel = 0.4;
base_bottom_inset = 0.32;
base_top_bevel = 0.9;
cut_height = cradle_depth + 1;

function seat_angle(height) = acos(1 - height / seat_radius);
function seat_x(angle) = seat_flat_length / 2 + seat_radius * sin(angle);
function seat_z(angle) = seat_height + seat_radius * (1 - cos(angle));

cradle_half_length = seat_x(seat_angle(cradle_depth)) + 3.2;
cradle_width = 2 * (channel_half_width + 5.5);
base_length = wheelbase + 2 * ceil(cradle_half_length + 5);

assert(tire_diameter > 0 && tire_width > 0 && side_clearance >= 0);
assert(seat_flat_length > 0 && cut_height < seat_radius);
assert(cradle_depth > 1.8 && base_thickness > base_top_bevel + base_bottom_bevel);
assert(wheelbase > 2 * cradle_half_length && base_width > cradle_width + 10);

// The waist gives the hinged claws more room on either side of the body.
module base_outline() {
    end_x = base_length / 2;
    edge_y = base_width / 2;
    outline = [
        [0, edge_y - 5], [wheelbase * 0.22, edge_y - 5],
        [wheelbase * 0.43, edge_y], [end_x - 8, edge_y],
        [end_x, edge_y - 8]
    ];
    offset(r = 2.4) offset(delta = -2.4)
        polygon(concat(
            outline,
            [for (i = [len(outline) - 1 : -1 : 0]) [outline[i].x, -outline[i].y]],
            [for (i = [1 : len(outline) - 1]) [-outline[i].x, -outline[i].y]],
            [for (i = [len(outline) - 1 : -1 : 1]) [-outline[i].x, outline[i].y]]
        ));
}

module cradle_outline() {
    radius = 2.8;
    offset(r = radius)
        square([2 * (cradle_half_length - radius), cradle_width - 2 * radius],
               center = true);
}

// Extrude an outline between two scaled profiles to form the edge bevels.
module slab(bottom_z, top_z, length, width, bottom_inset = 0, top_inset = 0) {
    lower = [1 - 2 * bottom_inset / length, 1 - 2 * bottom_inset / width];
    upper = [1 - 2 * top_inset / length, 1 - 2 * top_inset / width];
    translate([0, 0, bottom_z])
        linear_extrude(height = top_z - bottom_z, slices = 1,
                       scale = [upper.x / lower.x, upper.y / lower.y])
            scale(lower) children();
}

module base() {
    shoulder = base_thickness - base_top_bevel;
    slab(0, base_bottom_bevel, base_length, base_width, base_bottom_inset) base_outline();
    slab(base_bottom_bevel, shoulder, base_length, base_width) base_outline();
    slab(shoulder, base_thickness, base_length, base_width, 0, base_top_bevel) base_outline();
}

module cradle() {
    length = 2 * cradle_half_length;
    shoulder = stand_height - cradle_bevel;
    slab(seat_height - 0.25, shoulder, length, cradle_width) cradle_outline();
    slab(shoulder, stand_height, length, cradle_width, 0, cradle_bevel) cradle_outline();
}

module wheel_pocket() {
    angle = seat_angle(cut_height);
    steps = 36;
    lip_start = stand_height - 1.6;
    lip_end = stand_height + 1;
    lip_width = channel_half_width + entry_flare;
    intersection() {
        // A longitudinal arc at each end stops the wheel from rolling out.
        rotate([90, 0, 0])
            linear_extrude(height = cradle_width + 2, center = true)
                polygon(concat(
                    [for (i = [steps : -1 : 0]) [-seat_x(angle * i / steps), seat_z(angle * i / steps)]],
                    [for (i = [0 : steps]) [seat_x(angle * i / steps), seat_z(angle * i / steps)]]
                ));

        // The transverse channel widens at the lip to guide the tire in.
        multmatrix([[0, 0, 1, 0], [1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1]])
            linear_extrude(height = 2 * cradle_half_length + 2, center = true)
                polygon([
                    [-channel_half_width, seat_height - 1], [channel_half_width, seat_height - 1],
                    [channel_half_width, lip_start], [lip_width, stand_height],
                    [lip_width, lip_end], [-lip_width, lip_end],
                    [-lip_width, stand_height], [-channel_half_width, lip_start]
                ]);
    }
}

difference() {
    union() {
        base();
        for (x = [-wheelbase / 2, wheelbase / 2])
            translate([x, 0, 0]) cradle();
    }
    for (x = [-wheelbase / 2, wheelbase / 2])
        translate([x, 0, 0]) wheel_pocket();
}

if ($preview && show_tires)
    for (x = [-wheelbase / 2, wheelbase / 2])
        %translate([x, 0, seat_height + tire_diameter / 2])
            rotate([90, 0, 0]) cylinder(d = tire_diameter, h = tire_width, center = true);
