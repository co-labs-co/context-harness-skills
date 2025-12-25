# OpenSCAD Primitives Reference

Complete reference for OpenSCAD primitive shapes.

## Resolution Variables

Control mesh quality for curved surfaces (set at top of script):

```openscad
$fa = 1;   // Minimum angle for circle segments (degrees)
$fs = 0.4; // Minimum segment size (mm)
```

- Lower values = smoother curves, more triangles
- Higher values = faster rendering, more faceted

## cube()

Rectangular box (solid).

```openscad
cube(size=[x, y, z], center=true/false)
```

### Parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| size | number or vector | 10 | Size(s) of box |
| center | boolean | false | If true, centered at origin |

### Examples

```openscad
// 10mm cube at origin
cube(10);

// 20x30x40 box
cube([20, 30, 40]);

// Centered box
cube([20, 20, 10], center=true);

// Position cube
translate([10, 10, 0])
    cube([20, 20, 10]);
```

## sphere()

Sphere (solid).

```openscad
sphere(r=radius, d=diameter)
```

### Parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| r | number | 1 | Radius |
| d | number | - | Diameter (overrides r if specified) |

### Examples

```openscad
// 10mm radius sphere
sphere(r=10);

// 20mm diameter sphere
sphere(d=20);

// Position sphere
translate([10, 0, 0])
    sphere(r=5);
```

## cylinder()

Cylinder (solid).

```openscad
cylinder(h=height, r=radius, r1=top_radius, r2=bottom_radius, d=diameter, d1=top_diameter, d2=bottom_diameter, center=true/false)
```

### Parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| h | number | 1 | Height |
| r | number | 1 | Radius (same for top and bottom) |
| r1 | number | 1 | Top radius (if specified separately) |
| r2 | number | 1 | Bottom radius (if specified separately) |
| d | number | - | Diameter (overrides r) |
| d1 | number | - | Top diameter (overrides r1) |
| d2 | number | - | Bottom diameter (overrides r2) |
| center | boolean | false | If true, centered at origin |

### Examples

```openscad
// 10mm high, 5mm radius cylinder
cylinder(h=10, r=5);

// Cone (tapered)
cylinder(h=20, r1=10, r2=5);

// Centered cylinder
cylinder(h=10, r=5, center=true);

// Position cylinder
translate([10, 10, 0])
    cylinder(h=10, r=5);
```

## polyhedron()

Arbitrary 3D shape defined by points and faces.

```openscad
polyhedron(points=[...], faces=[...], convexity=N)
```

### Parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| points | vector | - | List of [x,y,z] coordinates |
| faces | vector | - | List of point indices (triangles) |
| convexity | number | 1 | Optimization for CSG operations |

### Examples

```openscad
// Tetrahedron
polyhedron(
    points = [
        [0, 0, 0],    // point 0
        [10, 0, 0],   // point 1
        [0, 10, 0],   // point 2
        [0, 0, 10]    // point 3
    ],
    faces = [
        [0, 1, 2],  // bottom triangle
        [0, 1, 3],  // side 1
        [1, 2, 3],  // side 2
        [2, 0, 3]   // side 3
    ]
);

// Pyramid
polyhedron(
    points = [
        [-10, -10, 0],  // 0
        [10, -10, 0],   // 1
        [10, 10, 0],    // 2
        [-10, 10, 0],   // 3
        [0, 0, 20]      // 4 (apex)
    ],
    faces = [
        [0, 1, 2, 3],  // base (quad)
        [0, 1, 4],    // side 1
        [1, 2, 4],    // side 2
        [2, 3, 4],    // side 3
        [3, 0, 4]     // side 4
    ],
    convexity = 10
);
```

## square()

2D square/rectangle (for extrusion).

```openscad
square(size=[x, y], center=true/false)
```

### Examples

```openscad
// 10mm square
square(10);

// 20x30 rectangle
square([20, 30]);

// Centered square
square([20, 20], center=true);

// Extrude to 3D
linear_extrude(height=10)
    square(20);
```

## circle()

2D circle (for extrusion).

```openscad
circle(r=radius, d=diameter)
```

### Examples

```openscad
// 10mm radius circle
circle(r=10);

// 20mm diameter circle
circle(d=20);

// Extrude to 3D (cylinder)
linear_extrude(height=10)
    circle(r=5);

// Rotate extrude (torus)
rotate_extrude(angle=360)
    translate([20, 0, 0])
        circle(r=5);
```

## polygon()

2D polygon (for extrusion).

```openscad
polygon(points=[...], paths=[...], convexity=N)
```

### Examples

```openscad
// Triangle
polygon(points = [
    [0, 0],
    [10, 0],
    [5, 10]
]);

// Extrude to 3D
linear_extrude(height=10)
    polygon(points = [
        [0, 0],
        [20, 0],
        [20, 10],
        [10, 10],
        [10, 20],
        [0, 20]
    ]);
```

## text()

2D text (for extrusion).

```openscad
text(text, size, font, halign, valign, spacing, direction, language, script)
```

### Common Parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| text | string | - | Text string |
| size | number | 10 | Text height |
| font | string | - | Font name |
| halign | string | "left" | Horizontal align: left/center/right |
| valign | string | "baseline" | Vertical align: baseline/top/center/bottom |

### Examples

```openscad
// Simple text
text("Hello", size=10);

// Centered text
text("World", size=15, halign="center", valign="center");

// Extrude to 3D
linear_extrude(height=2)
    text("3D PRINT", size=20);
```

## Importing Files

### import()

Import STL, OBJ, OFF, or AMF files.

```openscad
import("model.stl");
import("part.obj");

// Transform imported model
translate([10, 0, 0])
    rotate([90, 0, 0])
        import("model.stl");
```

### import_dxf()

Import 2D DXF files.

```openscad
// Import and extrude
linear_extrude(height=5)
    import_dxf("drawing.dxf");

// Import and rotate_extrude
rotate_extrude(angle=360)
    import_dxf("profile.dxf");
```

### import_stl()

Import STL files explicitly.

```openscad
import_stl("model.stl");
```

## Summary Table

| Primitive | Dimensions | Common Use |
|-----------|------------|------------|
| cube | 3D | Boxes, enclosures |
| sphere | 3D | Balls, domes |
| cylinder | 3D | Rods, tubes, holes |
| polyhedron | 3D | Arbitrary shapes |
| square | 2D | Extruded boxes |
| circle | 2D | Extruded cylinders/torus |
| polygon | 2D | Extruded custom shapes |
| text | 2D | Engraved/embossed text |
