// Assembly Template - Combining multiple parts
// Resolution control for 3D printing quality
$fa = 1;
$fs = 0.4;

// ========== PARAMETERS ==========
box_width = 50;
box_depth = 30;
box_height = 20;
lid_thickness = 3;
wall_thickness = 2;
corner_radius = 2;
fit_tolerance = 0.2;

// ========== MODULES ==========

module rounded_box(w, d, h, r) {
    minkowski() {
        cube([w-2*r, d-2*r, h-2*r]);
        sphere(r=r);
    }
}

module main_box(w, d, h, wt, r) {
    difference() {
        rounded_box(w, d, h, r);
        translate([wt, wt, wt])
            cube([w-2*wt, d-2*wt, h-wt+1]);
    }
}

module lid(w, d, t, wt, ft) {
    translate([-t, -t, h])
        difference() {
            rounded_box(w+2*t, d+2*t, t, r);
            translate([t+ft, t+ft, -1])
                cube([w+t-2*ft, d+t-2*ft, t+2]);
        }
}

module assembly() {
    // Main box
    color([0.8, 0.4, 0.2])
        main_box(box_width, box_depth, box_height, wall_thickness, corner_radius);

    // Lid (positioned above box)
    translate([box_width/2 + lid_thickness*1.5, box_depth/2 + lid_thickness*1.5, box_height + lid_thickness + 5])
        color([0.6, 0.3, 0.1])
            lid(box_width, box_depth, lid_thickness, wall_thickness, fit_tolerance);
}

// ========== RENDER ==========
assembly();
