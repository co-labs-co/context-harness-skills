// Parametric Design Template
// Resolution control for 3D printing quality
$fa = 1;
$fs = 0.4;

// ========== PARAMETERS ==========
width = 50;
depth = 40;
height = 30;
wall_thickness = 3;
corner_radius = 2;
num_mounting_holes = 4;
hole_diameter = 6;
hole_offset = 10;
add_text = true;
text_string = "OpenSCAD";
text_size = 8;

// ========== MODULES ==========

module rounded_box(w, d, h, r) {
    minkowski() {
        cube([w-2*r, d-2*r, h-2*r]);
        sphere(r=r);
    }
}

module mounting_hole(x, y, dia, h) {
    translate([x, y, -1])
        cylinder(h=h+2, r=dia/2);
}

// ========== MAIN MODEL ==========

difference() {
    // Main box with rounded corners
    rounded_box(width, depth, height, corner_radius);

    // Hollow interior
    translate([wall_thickness, wall_thickness, wall_thickness])
        cube([width-2*wall_thickness,
              depth-2*wall_thickness,
              height-wall_thickness+1]);

    // Mounting holes
    if (num_mounting_holes >= 1) {
        mounting_hole(hole_offset, hole_offset, hole_diameter, height);
    }
    if (num_mounting_holes >= 2) {
        mounting_hole(width-hole_offset, hole_offset, hole_diameter, height);
    }
    if (num_mounting_holes >= 3) {
        mounting_hole(hole_offset, depth-hole_offset, hole_diameter, height);
    }
    if (num_mounting_holes >= 4) {
        mounting_hole(width-hole_offset, depth-hole_offset, hole_diameter, height);
    }
}

// Engraved text
if (add_text) {
    color([0.2, 0.2, 0.2])
        translate([width/2, depth/2, height-0.5])
            linear_extrude(height=1)
                text(text_string, size=text_size, halign="center", valign="center");
}
