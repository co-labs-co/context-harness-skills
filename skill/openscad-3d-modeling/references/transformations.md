# OpenSCAD Transformations Reference

Complete reference for transforming OpenSCAD shapes.

## translate()

Move shape by [x, y, z] offset.

```openscad
translate([x, y, z])
    shape();
```

### Examples

```openscad
// Move cube 10mm along X axis
translate([10, 0, 0])
    cube([10, 10, 10]);

// Move in 3D
translate([10, 5, -2])
    sphere(r=5);

// Multiple translates
translate([10, 0, 0])
    translate([0, 10, 0])
        cube(5);
```

## rotate()

Rotate shape around axes.

```openscad
rotate([x_deg, y_deg, z_deg])
    shape();
```

### Parameters

Rotates around X, Y, Z axes in order.

### Examples

```openscad
// Rotate 90 degrees around X axis
rotate([90, 0, 0])
    cylinder(h=20, r=5);

// Rotate 45 degrees around Z axis
rotate([0, 0, 45])
    cube([20, 10, 5]);

// Multi-axis rotation
rotate([45, 30, 15])
    sphere(r=10);

// Rotate around different axis
translate([10, 0, 0])
    rotate([0, 90, 0])  // Rotate around Y axis
        cylinder(h=10, r=5);
```

### Rotation vs Translate Order

**Important**: Order matters!

```openscad
// Rotate then translate
rotate([0, 0, 45])
    translate([10, 0, 0])
        cube(5);
// Result: Cube at 10mm distance, rotated with coordinate system

// Translate then rotate
translate([10, 0, 0])
    rotate([0, 0, 45])
        cube(5);
// Result: Cube orbits the origin (different position)
```

## scale()

Resize shape by factor.

```openscad
scale([x_factor, y_factor, z_factor])
    shape();
```

### Examples

```openscad
// Double size on all axes
scale([2, 2, 2])
    cube(10);  // Now 20x20x20

// Stretch only X axis
scale([2, 1, 1])
    cube([10, 10, 10]);  // Now 20x10x10

// Flatten shape
scale([1, 1, 0.5])
    cube([20, 20, 10]);  // Now 20x20x5

// Negative scale (mirror)
scale([-1, 1, 1])
    cube(10);  // Mirrored across YZ plane
```

## resize()

Resize shape to specific dimensions.

```openscad
resize([x, y, z])
    shape();
```

### Examples

```openscad
// Resize sphere to specific dimensions
resize([20, 20, 20])
    sphere(r=10);  // Now exactly 20mm cube containing sphere

// Auto-fit one dimension
resize([0, 20, 0])  // 0 = auto-size based on aspect ratio
    cube([10, 5, 10]);  // Y is 20mm, X/Z scale proportionally

// Resize with auto dimensions
resize([20, 0, 10])
    sphere(r=10);  // Y auto-sized to preserve aspect ratio
```

## mirror()

Mirror shape across plane.

```openscad
mirror([x, y, z])
    shape();
```

### Examples

```openscad
// Mirror across X axis
mirror([1, 0, 0])
    cube(10);

// Mirror across Y axis
mirror([0, 1, 0])
    sphere(r=5);

// Mirror across both X and Y
mirror([1, 1, 0])
    cylinder(h=10, r=5);

// Create symmetrical object
union() {
    cube([10, 5, 10]);
    translate([10, 0, 0])
        mirror([1, 0, 0])
            cube([10, 5, 10]);
}
```

## color()

Add color to shape.

```openscad
color([r, g, b, alpha])
    shape();

color("colorname")
    shape();
```

### Parameters

| Method | Description |
|--------|-------------|
| [r, g, b] | RGB values (0-1) |
| [r, g, b, a] | RGBA values (0-1), alpha = opacity |
| "colorname" | CSS color name |

### Examples

```openscad
// RGB color
color([1, 0, 0])  // Red
    cube(10);

// RGBA color (transparent)
color([0, 1, 0, 0.5])  // Semi-transparent green
    sphere(r=5);

// Color name
color("blue")
    cylinder(h=10, r=5);

// Multiple colors
union() {
    color("red") cube(10);
    translate([10, 0, 0])
        color("blue") cube(10);
    translate([20, 0, 0])
        color([0, 1, 0]) cube(10);  // Green
}
```

## offset()

Expand/shrink 2D shapes (for extrusion).

```openscad
offset(r=delta)
    2d_shape();

offset(r=delta, chamfer=true/false)
    2d_shape();
```

### Examples

```openscad
// Expand circle (make thicker)
difference() {
    offset(r=5)
        circle(r=10);
    circle(r=10);
}

// Shrink shape
offset(r=-2)
    square([20, 20]);

// Chamfer instead of round
offset(r=2, chamfer=true)
    square([20, 20]);

// Extrude offset shape
linear_extrude(height=5)
    offset(r=2)
        square(10);
```

## hull()

Convex hull around shapes.

```openscad
hull()
{
    shape1();
    shape2();
    // ...
}
```

### Examples

```openscad
// Create chamfered box
hull() {
    cube([20, 20, 1]);
    translate([1, 1, 19])
        cube([18, 18, 1]);
}

// Connect two spheres with hull
hull() {
    translate([0, 0, 0])
        sphere(r=5);
    translate([20, 0, 0])
        sphere(r=8);
}

// Create rounded box
hull() {
    cube([20, 20, 1], center=true);
    translate([0, 0, 19])
        cube([20, 20, 1], center=true);
}
```

## minkowski()

Minkowski sum (shapes "swept" together).

```openscad
minkowski()
{
    shape1();
    shape2();
}
```

### Examples

```openscad
// Add rounded edges to cube
minkowski() {
    cube([20, 20, 10]);
    sphere(r=2);  // Rounds all edges
}

// Create rounded box with specific corner radius
minkowski() {
    cube([16, 16, 6]);  // Inner size
    sphere(r=2);  // Corner radius
}
// Result: 20x20x10 box with 2mm rounded corners

// Add rounded edges to square (2D)
linear_extrude(height=10)
    minkowski() {
        square(16);
        circle(r=2);
    }
```

## multmatrix()

Apply arbitrary transformation matrix.

```openscad
multmatrix(matrix)
    shape();
```

### Format

4x4 transformation matrix:

```
[scale_x,    shear_xy, shear_xz, translate_x]
[shear_yx,   scale_y,  shear_yz, translate_y]
[shear_zx,   shear_zy, scale_z,  translate_z]
[0,          0,       0,         1]
```

### Examples

```openscad
// Skew transform
multmatrix([[1, 0, 0, 0],
            [0.5, 1, 0, 0],  // Skew X based on Y
            [0, 0, 1, 0],
            [0, 0, 0, 1]])
    cube([10, 10, 10]);

// Combined transform
multmatrix([[2, 0, 0, 10],  // Scale X by 2, translate X by 10
            [0, 1, 0, 0],
            [0, 0, 1, 0],
            [0, 0, 0, 1]])
    sphere(r=5);
```

## Transformation Chains

Multiple transformations can be chained:

```openscad
translate([10, 10, 0])
    rotate([0, 0, 45])
        scale([2, 2, 1])
            color("red")
                cube([10, 10, 10]);
```

### Important: Order Matters!

Transformations are applied from inner to outer:

```openscad
// Rotate first, then translate
translate([10, 0, 0])
    rotate([0, 0, 45])
        cube(10);

// Result: Cube at (10, 0, 0) with its own rotation
```

vs

```openscad
// Translate first, then rotate
rotate([0, 0, 45])
    translate([10, 0, 0])
        cube(10);

// Result: Cube orbits origin at (10, 0, 0), rotated by 45 degrees
```

## Common Transformation Patterns

### Centered Object

```openscad
translate([width/2, depth/2, 0])
    cube([width, depth, height]);
```

### Rotated and Positioned

```openscad
translate([x, y, z])
    rotate([rx, ry, rz])
        shape();
```

### Pattern of Objects

```openscad
for (i = [0:4]) {
    translate([i * 20, 0, 0])
        cube(10);
}
```

### Symmetrical Object

```openscad
union() {
    translate([-offset, 0, 0])
        shape();
    mirror([1, 0, 0])
        translate([-offset, 0, 0])
            shape();
}
```

## Summary Table

| Transformation | Purpose | Dimensions |
|----------------|---------|------------|
| translate | Move shape | 3D offset |
| rotate | Rotate shape | 3D angles |
| scale | Resize by factor | 3D factors |
| resize | Resize to size | 3D dimensions |
| mirror | Mirror across plane | 3D vector |
| color | Add color | RGB/RGBA or name |
| offset | Expand/shrink | 2D only |
| hull | Convex hull | 3D |
| minkowski | Minkowski sum | 3D |
| multmatrix | Arbitrary matrix | 4x4 matrix |
