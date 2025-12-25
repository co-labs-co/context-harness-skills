// Mechanical Part Template
// Resolution control for 3D printing quality
$fa = 1;
$fs = 0.4;

// Parameters
plate_width = 100;
plate_depth = 60;
plate_thickness = 5;
hole_diameter = 8;
hole_offset_x = 15;
hole_offset_y = 15;
corner_radius = 3;

difference() {
    // Main plate with rounded corners
    minkowski() {
        cube([plate_width-2*corner_radius,
              plate_depth-2*corner_radius,
              plate_thickness-2*corner_radius]);
        sphere(r=corner_radius);
    }

    // Mounting holes (with small overlap)
    translate([hole_offset_x, hole_offset_y, -1])
        cylinder(h=plate_thickness+2, r=hole_diameter/2);

    translate([plate_width-hole_offset_x, hole_offset_y, -1])
        cylinder(h=plate_thickness+2, r=hole_diameter/2);

    translate([hole_offset_x, plate_depth-hole_offset_y, -1])
        cylinder(h=plate_thickness+2, r=hole_diameter/2);

    translate([plate_width-hole_offset_x, plate_depth-hole_offset_y, -1])
        cylinder(h=plate_thickness+2, r=hole_diameter/2);
}
