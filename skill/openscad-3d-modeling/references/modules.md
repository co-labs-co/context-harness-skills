# OpenSCAD Modules and Patterns

Reusable OpenSCAD modules and common patterns.

## What are Modules?

Modules are reusable functions that encapsulate geometry. They allow you to:

- Create complex shapes from simple operations
- Parameterize designs
- Replicate geometry with different values
- Keep code organized

## Module Definition

```openscad
module module_name(param1=default, param2=default, ...) {
    // Module body
    shape();
}
```

### Example: Simple Module

```openscad
module bolt_hole(length=10, diameter=5) {
    cylinder(h=length, r=diameter/2);
}

// Use module
bolt_hole(length=15, diameter=8);
```

## Common Modules

### Hollow Box

```openscad
module hollow_box(width, depth, height, wall_thick) {
    difference() {
        cube([width, depth, height]);
        translate([wall_thick, wall_thick, wall_thick])
            cube([width-2*wall_thick,
                  depth-2*wall_thick,
                  height-wall_thick]);
    }
}

// Use
hollow_box(width=50, depth=40, height=20, wall_thick=2);
```

### Box with Lid

```openscad
module box_with_lid(width, depth, height, wall_thick, lid_thick=2) {
    // Main box
    difference() {
        cube([width, depth, height]);
        translate([wall_thick, wall_thick, wall_thick])
            cube([width-2*wall_thick,
                  depth-2*wall_thick,
                  height-wall_thick]);
    }

    // Lid lip (inner rim)
    translate([wall_thick*0.5, wall_thick*0.5, height-wall_thick-lid_thick])
        difference() {
            cube([width-wall_thick, depth-wall_thick, lid_thick*2]);
            translate([wall_thick, wall_thick, -1])
                cube([width-3*wall_thick,
                      depth-3*wall_thick,
                      lid_thick*2+2]);
        }
}
```

### Fillet

```openscad
module fillet(radius, length) {
    difference() {
        translate([-radius, -radius, 0])
            cube([radius, radius, length]);
        translate([0, 0, -1])
            cylinder(h=length+2, r=radius);
    }
}

// Use fillet to round edges
difference() {
    cube([20, 20, 10]);

    // Fillet corners
    translate([0, 20, 0])
        rotate([0, 0, 180])
            fillet(3, 12);

    translate([20, 20, 0])
        rotate([0, 0, 90])
            fillet(3, 12);

    translate([20, 0, 0])
        fillet(3, 12);
}
```

### Chamfered Box

```openscad
module chamfered_box(width, depth, height, chamfer=2) {
    hull() {
        translate([chamfer, chamfer, 0])
            cube([width-2*chamfer, depth-2*chamfer, height]);
        translate([0, 0, 0])
            cube([width, depth, 0.01]);
    }
}

// Use
chamfered_box(width=40, depth=30, height=10, chamfer=3);
```

### Rounded Box (using minkowski)

```openscad
module rounded_box(width, depth, height, corner_radius) {
    minkowski() {
        cube([width-2*corner_radius,
              depth-2*corner_radius,
              height-2*corner_radius]);
        sphere(r=corner_radius);
    }
}

// Use
rounded_box(width=40, depth=30, height=10, corner_radius=2);
```

### Bracket (L-shape with holes)

```openscad
module bracket(width=40, height=30, thickness=5, hole_diameter=8) {
    difference() {
        // L-shape
        union() {
            cube([width, thickness, thickness]);
            cube([thickness, height, thickness]);
        }
        // Mounting holes
        translate([width/2, -1, thickness/2])
            rotate([-90, 0, 0])
                cylinder(h=thickness+2, r=hole_diameter/2);
        translate([-1, height/2, thickness/2])
            rotate([0, 90, 0])
                cylinder(h=thickness+2, r=hole_diameter/2);
    }
}

// Use
bracket(width=50, height=40, thickness=6, hole_diameter=10);
```

### Gear

```openscad
module gear(teeth=8, radius=20, thickness=5, hole_diameter=5) {
    difference() {
        union() {
            // Main body
            cylinder(h=thickness, r=radius);
            // Teeth
            for (i = [0:teeth-1]) {
                rotate([0, 0, i * 360/teeth])
                    translate([radius, 0, 0])
                        cube([radius/2, radius/teeth*2, thickness], center=true);
            }
        }
        // Center hole
        cylinder(h=thickness+1, r=hole_diameter/2, center=true);
    }
}

// Use
gear(teeth=12, radius=15, thickness=4, hole_diameter=8);
```

### Washer

```openscad
module washer(outer_diameter, inner_diameter, thickness) {
    difference() {
        cylinder(h=thickness, r=outer_diameter/2);
        cylinder(h=thickness+1, r=inner_diameter/2, center=true);
    }
}

// Use
washer(outer_diameter=20, inner_diameter=10, thickness=2);
```

### Spacer

```openscad
module spacer(outer_diameter, inner_diameter, length) {
    difference() {
        cylinder(h=length, r=outer_diameter/2);
        cylinder(h=length+1, r=inner_diameter/2, center=true);
    }
}

// Use
spacer(outer_diameter=15, inner_diameter=8, length=20);
```

### Pipe/Tube

```openscad
module pipe(outer_diameter, inner_diameter, length) {
    difference() {
        cylinder(h=length, r=outer_diameter/2);
        cylinder(h=length+1, r=inner_diameter/2, center=true);
    }
}

// Use
pipe(outer_diameter=30, inner_diameter=25, length=100);
```

### Flange

```openscad
module flange(outer_diameter, pipe_diameter, thickness, hole_diameter, num_holes=4) {
    difference() {
        cylinder(h=thickness, r=outer_diameter/2);
        // Center hole
        cylinder(h=thickness+1, r=pipe_diameter/2, center=true);
        // Bolt holes
        bolt_radius = (outer_diameter + pipe_diameter) / 4;
        for (i = [0:num_holes-1]) {
            rotate([0, 0, i * 360/num_holes])
                translate([bolt_radius, 0, -1])
                    cylinder(h=thickness+2, r=hole_diameter/2);
        }
    }
}

// Use
flange(outer_diameter=100, pipe_diameter=60, thickness=10, hole_diameter=10, num_holes=6);
```

### Knob

```openscad
module knob(diameter, height, hole_diameter, grip_diameter=3) {
    difference() {
        union() {
            // Main cylinder
            cylinder(h=height, r=diameter/2);
            // Grips
            for (i = [0:15]) {
                rotate([0, 0, i * 360/16])
                    translate([diameter/2, 0, height/2])
                        sphere(r=grip_diameter/2);
            }
        }
        // Center hole
        cylinder(h=height+1, r=hole_diameter/2, center=true);
    }
}

// Use
knob(diameter=40, height=15, hole_diameter=8, grip_diameter=4);
```

### Hex Nut

```openscad
module hex_nut(size=10, thickness=5, hole_diameter=5) {
    difference() {
        cylinder(h=thickness, r=size/2 * 1.155, $fn=6);
        cylinder(h=thickness+1, r=hole_diameter/2, center=true);
    }
}

// Use
hex_nut(size=12, thickness=6, hole_diameter=8);
```

### Hex Bolt Head

```openscad
module hex_bolt_head(size=10, thickness=5) {
    cylinder(h=thickness, r=size/2 * 1.155, $fn=6);
}

// Use
hex_bolt_head(size=14, thickness=7);
```

## Advanced Patterns

### Grid of Objects

```openscad
module object_grid(rows, cols, spacing, size) {
    for (x = [0:cols-1]) {
        for (y = [0:rows-1]) {
            translate([x * spacing, y * spacing, 0])
                cube(size, center=true);
        }
    }
}

// Use
object_grid(rows=3, cols=4, spacing=15, size=10);
```

### Circular Array

```openscad
module circular_array(count, radius, object_size) {
    for (i = [0:count-1]) {
        rotate([0, 0, i * 360/count])
            translate([radius, 0, 0])
                cube(object_size, center=true);
    }
}

// Use
circular_array(count=8, radius=30, object_size=5);
```

### Parametric Box with Lid

```openscad
module parametric_box(width, depth, height, wall_thick, lid_height=10) {
    // Main box
    difference() {
        cube([width, depth, height]);
        translate([wall_thick, wall_thick, wall_thick])
            cube([width-2*wall_thick,
                  depth-2*wall_thick,
                  height-wall_thick]);
    }

    // Lid
    translate([0, 0, height])
        difference() {
            cube([width+2*wall_thick, depth+2*wall_thick, lid_height]);
            translate([wall_thick*1.5, wall_thick*1.5, wall_thick])
                cube([width-wall_thick,
                      depth-wall_thick,
                      lid_height-wall_thick]);
        }
}

// Use
parametric_box(width=50, depth=40, height=30, wall_thick=3, lid_height=15);
```

### Snap-fit Connector

```openscad
module snap_fit(width, thickness, length, snap_size=2) {
    difference() {
        cube([width, thickness, length]);
        // Cutout for snap
        translate([width/2 - snap_size, -1, length-snap_size*2])
            cube([snap_size*2, thickness+2, snap_size*2]);
    }
    // Snap tab
    translate([width/2 - snap_size/2, thickness, length-snap_size])
        cube([snap_size, snap_size/2, snap_size]);
}

// Use
snap_fit(width=10, thickness=2, length=20, snap_size=2);
```

### Living Hinge (for flexible joints)

```openscad
module living_hinge(width, height, thickness, num_lines=20, line_spacing=2) {
    difference() {
        cube([width, height, thickness]);
        for (i = [0:num_lines-1]) {
            translate([0, i * line_spacing, -1])
                cube([width, thickness/2, thickness+2]);
        }
    }
}

// Use
living_hinge(width=50, height=30, thickness=2, num_lines=15);
```

## Tips for Good Module Design

1. **Use descriptive names** that explain what the module creates
2. **Provide sensible defaults** for common parameters
3. **Parameterize dimensions** that users might want to change
4. **Add comments** for complex logic
5. **Keep modules focused** on one purpose
6. **Use consistent coordinate systems** (e.g., origin at bottom-left)

## Example: Complete Parametric Part

```openscad
module mounting_plate(width=100, depth=60, thickness=5,
                     hole_diameter=6, hole_offset=10,
                     corner_radius=3) {
    difference() {
        rounded_box(width, depth, thickness, corner_radius);

        // Corner holes
        translate([hole_offset, hole_offset, -1])
            cylinder(h=thickness+2, r=hole_diameter/2);

        translate([width-hole_offset, hole_offset, -1])
            cylinder(h=thickness+2, r=hole_diameter/2);

        translate([hole_offset, depth-hole_offset, -1])
            cylinder(h=thickness+2, r=hole_diameter/2);

        translate([width-hole_offset, depth-hole_offset, -1])
            cylinder(h=thickness+2, r=hole_diameter/2);
    }
}

// Submodule: rounded_box
module rounded_box(width, depth, height, corner_radius) {
    minkowski() {
        cube([width-2*corner_radius,
              depth-2*corner_radius,
              height-2*corner_radius]);
        sphere(r=corner_radius);
    }
}

// Use
mounting_plate(width=120, depth=80, thickness=6,
              hole_diameter=8, hole_offset=15, corner_radius=4);
```
