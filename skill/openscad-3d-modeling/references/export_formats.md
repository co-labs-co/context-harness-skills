# OpenSCAD Export Formats

Reference for exporting OpenSCAD models to various formats.

## Export Commands

General syntax:

```bash
openscad -o <output_file> <input.scad>
```

## Format Comparison

| Format | 2D/3D | Primary Use | Metadata | Color | Typical Size | Software Support |
|--------|--------|-------------|----------|-------|--------------|-------------------|
| STL | 3D | 3D Printing | None | No | Medium | Universal |
| 3MF | 3D | 3D Printing (Modern) | Yes | Yes | Small | Modern printers |
| OFF | 3D | General 3D | Minimal | No | Small | Many viewers |
| AMF | 3D | 3D Printing | Yes | Yes | Medium | Some printers |
| DXF | 2D | Laser Cutting / CNC | Yes | No | Small | CAD/CAM software |
| SVG | 2D | Web / Design | Yes | Yes | Small | Browsers/Design tools |
| PNG | 2D Image | Preview / Documentation | Yes | Yes | Medium | Any viewer |
| CSG | 3D | OpenSCAD Internal | Yes | No | Large | OpenSCAD only |

## STL (Stereolithography)

**Most common format for 3D printing**

### Export Command

```bash
openscad -o model.stl input.scad
```

### Characteristics

- Binary or ASCII format (default is binary)
- Contains only triangle mesh data
- No color, no metadata
- Widely supported by 3D printers and slicers
- Text-based STL: `openscad -o model.stl input.scad --export-format=ascii-stl`

### Use Cases

- 3D printing (FDM, SLA, SLS)
- Sending to print services
- Import into slicer software (Cura, PrusaSlicer, Simplify3D)

### Considerations

- File size can be large for complex models
- No unit information (assumed mm in most software)
- No curvature info (polygonal approximation)

### Export Options

```bash
# Export ASCII STL (text-based, larger)
openscad -o model_ascii.stl input.scad --export-format=ascii-stl

# Export binary STL (default, smaller)
openscad -o model.stl input.scad
```

## 3MF (3D Manufacturing Format)

**Modern format for 3D printing with metadata**

### Export Command

```bash
openscad -o model.3mf input.scad
```

### Characteristics

- XML-based format
- Supports color and metadata
- Smaller file size than STL
- Supports multiple materials
- Supported by modern printers (Windows 3D Builder, Ultimaker)

### Use Cases

- Color 3D printing
- Models with metadata (author, license, units)
- Modern 3D printing workflows
- Sharing with detailed information

### Advantages Over STL

- Built-in unit specification
- Compression (smaller files)
- Color support
- Better metadata handling

## OFF (Object File Format)

**Simple 3D format for interchange**

### Export Command

```bash
openscad -o model.off input.scad
```

### Characteristics

- ASCII text format
- Simple geometry description
- Lists vertices and faces
- No color or metadata
- Easy to parse programmatically

### Use Cases

- Quick interchange between tools
- Programmatic processing
- Debugging geometry
- Simple viewer display

### Example OFF File Structure

```
OFF
4 4 0
0 0 0
1 0 0
0 1 0
0 0 1
3 0 1 2
3 0 1 3
3 0 2 3
3 1 2 3
```

## AMF (Additive Manufacturing File Format)

**Alternative 3D printing format with features**

### Export Command

```bash
openscad -o model.amf input.scad
```

### Characteristics

- XML-based format
- Supports color, materials, textures
- Supports curved geometry (not just polygons)
- Not as widely supported as STL

### Use Cases

- Color 3D printing
- Models requiring curved surface data
- Advanced manufacturing applications

## DXF (Drawing Exchange Format)

**2D format for laser cutting and CNC**

### Export Command

```bash
openscad -o model.dxf input.scad
```

### Characteristics

- 2D only (projects 3D model to XY plane)
- Vector format (not raster)
- Widely supported by CAD/CAM software
- Supports layers and metadata

### Use Cases

- Laser cutting
- CNC machining
- Plasma cutting
- Import into CAD software
- 2D vector editing

### Export 2D from 3D

```openscad
// Project to 2D
projection(cut=true)
    cube([10, 10, 10]);

// Export
// Command: openscad -o cut.dxf model.scad
```

### Projection Options

```bash
# Cut projection (slice)
openscad -o cut.dxf model.scad --projection=cut

# Default projection (from camera view)
openscad -o view.dxf model.scad
```

## SVG (Scalable Vector Graphics)

**2D format for web and design**

### Export Command

```bash
openscad -o model.svg input.scad
```

### Characteristics

- 2D vector format
- Scalable without quality loss
- XML-based
- Supports styling and color
- Viewable in web browsers

### Use Cases

- Web display of models
- Design integration
- Vector editing (Inkscape, Illustrator)
- Documentation

### Export 2D Shapes

```openscad
// 2D shape for SVG export
square(20);
circle(r=10);
polygon(points = [[0,0], [10,0], [5,10]]);

// Export
// Command: openscad -o shape.svg model.scad
```

## PNG (Preview Image)

**Raster image for preview and documentation**

### Export Command

```bash
openscad -o preview.png input.scad
```

### Characteristics

- Raster image
- Preview quality (not full render quality)
- Useful for quick visualization
- Captures camera view

### Resolution Control

```bash
# High resolution preview
openscad -o preview.png input.scad --imgsize=4096,4096

# Default resolution
openscad -o preview.png input.scad

# Custom aspect ratio
openscad -o preview.png input.scad --imgsize=1920,1080
```

### Use Cases

- Quick preview of model
- Documentation
- Visual feedback during design
- Sharing with non-technical users

## CSG (Constructive Solid Geometry)

**OpenSCAD's internal format**

### Export Command

```bash
openscad -o model.csg input.scad
```

### Characteristics

- OpenSCAD internal format
- Preserves CSG operations
- Can be re-imported into OpenSCAD
- Text-based representation

### Use Cases

- Intermediate processing
- Debugging CSG operations
- OpenSCAD workflow automation
- Archiving design intent

## Multiple Exports

Export multiple formats in one command:

```bash
# Export both STL and PNG
openscad -o model.stl input.scad && openscad -o preview.png input.scad
```

## Batch Processing

Export multiple files:

```bash
# Export all .scad files in directory
for file in *.scad; do
    openscad -o "${file%.scad}.stl" "$file"
done
```

## Export Quality Control

### Resolution Variables

Set in script before export:

```openscad
$fa = 1;   // Minimum angle (degrees)
$fs = 0.4; // Minimum size (mm)

// Model
cube([20, 20, 20]);
```

### Quality vs File Size

| Quality | $fa | $fs | Detail Level | File Size |
|---------|-----|-----|--------------|------------|
| Low | 12 | 2 | Faceted | Small |
| Medium | 6 | 1 | Good | Medium |
| High | 2 | 0.5 | Smooth | Large |
| Very High | 1 | 0.2 | Very Smooth | Very Large |

## Export Workflow

```bash
# 1. Validate script
openscad -o /dev/null model.scad

# 2. Generate preview (fast)
openscad -o preview.png model.scad

# 3. Check preview
# (Review preview.png)

# 4. Export STL for printing
openscad -o model.stl model.scad

# 5. (Optional) Export 3MF for modern workflows
openscad -o model.3mf input.scad
```

## Command-Line Options Summary

| Option | Description | Example |
|--------|-------------|---------|
| `-o file` | Output file | `-o model.stl` |
| `--export-format=format` | Specify format | `--export-format=ascii-stl` |
| `--imgsize=width,height` | PNG resolution | `--imgsize=1920,1080` |
| `--projection=type` | Projection type | `--projection=cut` |
| `--render` | Force full render | `--render` |

## Troubleshooting

### Export Fails

```bash
# Check for syntax errors
openscad -o /dev/null model.scad

# Run with verbose output
openscad -o model.stl model.scad --render=true -v
```

### Slow Export

- Use preview for quick checks (faster)
- Reduce resolution ($fa, $fs)
- Check for complex CSG operations
- Use `--render` flag only when needed

### File Too Large

- Reduce resolution ($fa, $fs)
- Use ASCII STL for compression
- Use 3MF for better compression
- Simplify model geometry

## Best Practices

1. **Use STL** for standard 3D printing (most compatible)
2. **Use 3MF** for color models or modern workflows
3. **Use PNG** for previews and documentation
4. **Use DXF** for 2D laser cutting
5. **Set appropriate resolution** for your use case
6. **Validate** before final export
7. **Generate preview** before full render
