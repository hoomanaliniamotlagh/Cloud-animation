# HORO – Industrial cattle farm: downloaded assets only

**56 GLB files (51 distinct source models, including LOD variants). No custom-generated geometry is included.**

All files are unchanged source downloads. Original procedural supplements and their generator have been removed from the current branch. See [MISSING.md](MISSING.md) for missing or approximate models to be created separately by the user.

## Usage for Codex

1. Read the private studio repository `hoomanaliniamotlagh/AI-Animation-Studio-` AGENTS.md, README and current technical documentation. Read this asset pack [manifest.json](manifest.json).
2. Fetch only the relevant ZIP archives; extract into a local project assets directory retaining `models/`. Verify SHA-256 against manifest.
3. Tevy GLBs require MeshoptDecoder and KTX2Loader with the matching Basis transcoder files. Validate decoding in Three.js before using them. If decoding fails, report it and use a suitable confirmed stock alternative; do not generate missing models without permission.
4. glTF uses Y-up; normalize bounds, floor contact, heading and scale. Mesh counts do not guarantee useful mechanical joints. Inspect node names and hierarchy. Dairy cows are proxies, not beef calves. Tevy cow has 4 clips; Carve cow has 9 clips. Use LODs for crowds and avoid thousands of detailed skinned models.
5. The warehouse, generic fan, water trough, diesel genset, semi truck, retail chillers and doner kebab are not exact substitutes for the corresponding specialized equipment. Missing models are listed separately in MISSING.md. No paid services, new render engines, private studio changes or full render without approval.

## Download archives

- [biogas-01.zip](biogas-01.zip) — 6 files, 0.22 MB
- [feed-01.zip](feed-01.zip) — 1 files, 1.71 MB
- [feed-02.zip](feed-02.zip) — 1 files, 1.67 MB
- [feed-03.zip](feed-03.zip) — 1 files, 1.65 MB
- [feed-04.zip](feed-04.zip) — 2 files, 2.11 MB
- [feed-05.zip](feed-05.zip) — 5 files, 2.61 MB
- [feed-06.zip](feed-06.zip) — 7 files, 0.04 MB
- [finale-01.zip](finale-01.zip) — 1 files, 0.85 MB
- [livestock-01.zip](livestock-01.zip) — 1 files, 2.30 MB
- [livestock-02.zip](livestock-02.zip) — 1 files, 1.94 MB
- [livestock-03.zip](livestock-03.zip) — 2 files, 1.97 MB
- [livestock-04.zip](livestock-04.zip) — 7 files, 2.18 MB
- [livestock-05.zip](livestock-05.zip) — 6 files, 0.26 MB
- [processing-01.zip](processing-01.zip) — 3 files, 1.41 MB
- [processing-02.zip](processing-02.zip) — 7 files, 0.83 MB
- [transport-01.zip](transport-01.zip) — 5 files, 2.53 MB

## Complete source asset index

Mesh counts are unique meshes per GLB, not mechanical articulation. Source links and licenses are also included in the manifest and ZIP archives.

### Livestock / دامداری

| Model | GLB variants | Mesh counts (per variant) | Source |
|---|---|---|---|
| kernel-axial-flow-fan | [GLB](livestock-05.zip) | 12 | [kernelCAD](https://kernelcad.com/catalog/industrial-plant/axial-flow-fan/) |
| kernel-cow | [GLB](livestock-05.zip) | 25 | [kernelCAD](https://kernelcad.com/catalog/characters/cow/) |
| tevy-dairy-cow | [lod0](livestock-02.zip), [lod1](livestock-04.zip), [lod2](livestock-04.zip) | 1, 1, 1 | [tevy](https://tevy.dev/models/dairy-cow) |
| tevy-warehouse | [lod0](livestock-01.zip), [lod2](livestock-04.zip) | 13, 11 | [tevy](https://tevy.dev/models/warehouse) |
| tevy-wall-exhaust-fan | [lod1](livestock-05.zip) | 1 | [tevy](https://tevy.dev/models/wall-exhaust-fan) |
| tevy-temporary-mesh-fence-panel | [lod1](livestock-05.zip) | 1 | [tevy](https://tevy.dev/models/temporary-mesh-fence-panel) |
| tevy-roundpole-fence | [lod1](livestock-04.zip) | 1 | [tevy](https://tevy.dev/models/roundpole-fence) |
| tevy-road-worker | [lod1](livestock-04.zip) | 1 | [tevy](https://tevy.dev/models/road-worker) |
| tevy-hay-barn | [lod1](livestock-04.zip) | 1 | [tevy](https://tevy.dev/models/hay-barn) |
| grab-feed-trough | [GLB](livestock-03.zip) | 1 | [Grab3D](https://grab3d.com/models/props/feed-trough/) |
| grab-water-trough | [GLB](livestock-03.zip) | 2 | [Grab3D](https://grab3d.com/models/props/water-trough/) |
| carve-meadowbrook-farm-animals-holstein-dairy-cow | [GLB](livestock-04.zip) | 1 | [Carve](https://www.getcarve.app/guides/animated-farm-animals-glb) |
| carve-meadowbrook-farm-animals-shallow-wooden-feed-tray | [GLB](livestock-05.zip) | 1 | [Carve](https://www.getcarve.app/guides/animated-farm-animals-glb) |
| carve-meadowbrook-farm-animals-low-stone-water-trough | [GLB](livestock-05.zip) | 1 | [Carve](https://www.getcarve.app/guides/animated-farm-animals-glb) |

### Feed mill / خوراک دام

| Model | GLB variants | Mesh counts (per variant) | Source |
|---|---|---|---|
| kernel-bucket-elevator | [GLB](feed-05.zip) | 57 | [kernelCAD](https://kernelcad.com/catalog/industrial-plant/bucket-elevator/) |
| kernel-process-water-silo | [GLB](feed-06.zip) | 25 | [kernelCAD](https://kernelcad.com/catalog/industrial-plant/process-water-silo/) |
| kernel-screw-conveyor | [GLB](feed-06.zip) | 8 | [kernelCAD](https://kernelcad.com/catalog/industrial-plant/screw-conveyor/) |
| kernel-weigh-hopper | [GLB](feed-06.zip) | 25 | [kernelCAD](https://kernelcad.com/catalog/industrial-plant/weigh-hopper/) |
| kernel-farm-grain-auger | [GLB](feed-06.zip) | 13 | [kernelCAD](https://kernelcad.com/catalog/farm-machinery/farm-grain-auger/) |
| kernel-forage-wagon | [GLB](feed-06.zip) | 11 | [kernelCAD](https://kernelcad.com/catalog/farm-machinery/forage-wagon/) |
| kernel-grain-dryer | [GLB](feed-06.zip) | 13 | [kernelCAD](https://kernelcad.com/catalog/farm-machinery/grain-dryer/) |
| kernel-manure-spreader | [GLB](feed-06.zip) | 13 | [kernelCAD](https://kernelcad.com/catalog/farm-machinery/manure-spreader/) |
| tevy-farm-tractor | [lod0](feed-01.zip), [lod1](feed-05.zip) | 7, 7 | [tevy](https://tevy.dev/models/farm-tractor) |
| tevy-grain-silos | [lod0](feed-02.zip), [lod1](feed-05.zip) | 2, 2 | [tevy](https://tevy.dev/models/grain-silos) |
| tevy-grain-trailer | [lod1](feed-05.zip) | 8 | [tevy](https://tevy.dev/models/grain-trailer) |
| tevy-conveyor-belt-transfer | [lod1](feed-05.zip) | 3 | [tevy](https://tevy.dev/models/conveyor-belt-transfer) |
| grab-hay-bale | [GLB](feed-03.zip) | 1 | [Grab3D](https://grab3d.com/models/props/hay-bale/) |
| grab-hay-bale-stack | [GLB](feed-04.zip) | 1 | [Grab3D](https://grab3d.com/models/props/hay-bale-stack/) |
| grab-hopper | [GLB](feed-04.zip) | 1 | [Grab3D](https://grab3d.com/models/props/hopper/) |

### Biogas / بیوگاز

| Model | GLB variants | Mesh counts (per variant) | Source |
|---|---|---|---|
| kernel-centrifugal-pump | [GLB](biogas-01.zip) | 81 | [kernelCAD](https://kernelcad.com/catalog/industrial-plant/centrifugal-pump/) |
| kernel-diesel-generator-set | [GLB](biogas-01.zip) | 31 | [kernelCAD](https://kernelcad.com/catalog/industrial-plant/diesel-generator-set/) |
| kernel-biogas-flare-stack | [GLB](biogas-01.zip) | 71 | [kernelCAD](https://kernelcad.com/catalog/recycling-facility/biogas-flare-stack/) |
| kernel-biogas-holder | [GLB](biogas-01.zip) | 42 | [kernelCAD](https://kernelcad.com/catalog/recycling-facility/biogas-holder/) |
| kernel-digestate-separator | [GLB](biogas-01.zip) | 52 | [kernelCAD](https://kernelcad.com/catalog/recycling-facility/digestate-separator/) |
| kernel-anaerobic-digester-tank | [GLB](biogas-01.zip) | 86 | [kernelCAD](https://kernelcad.com/catalog/recycling-facility/anaerobic-digester-tank/) |

### Processing / فرآوری

| Model | GLB variants | Mesh counts (per variant) | Source |
|---|---|---|---|
| kernel-belt-conveyor | [GLB](processing-02.zip) | 40 | [kernelCAD](https://kernelcad.com/catalog/industrial-plant/belt-conveyor/) |
| kernel-centrifugal-chiller | [GLB](processing-02.zip) | 71 | [kernelCAD](https://kernelcad.com/catalog/industrial-plant/centrifugal-chiller/) |
| kernel-electrical-control-cabinet | [GLB](processing-02.zip) | 14 | [kernelCAD](https://kernelcad.com/catalog/industrial-plant/electrical-control-cabinet/) |
| kernel-palletizer-robot-cell | [GLB](processing-01.zip) | 54 | [kernelCAD](https://kernelcad.com/catalog/industrial-plant/palletizer-robot-cell/) |
| kernel-roller-conveyor-line | [GLB](processing-02.zip) | 37 | [kernelCAD](https://kernelcad.com/catalog/industrial-plant/roller-conveyor-line/) |
| tevy-factory-hall | [lod1](processing-01.zip) | 10 | [tevy](https://tevy.dev/models/factory-hall) |
| tevy-steel-pallet-rack | [lod1](processing-01.zip) | 1 | [tevy](https://tevy.dev/models/steel-pallet-rack) |
| tevy-robot-arm | [lod1](processing-02.zip) | 12 | [tevy](https://tevy.dev/models/robot-arm) |
| tevy-refrigerator | [lod1](processing-02.zip) | 4 | [tevy](https://tevy.dev/models/refrigerator) |
| tevy-multideck-dairy-chiller | [lod1](processing-02.zip) | 3 | [tevy](https://tevy.dev/models/multideck-dairy-chiller) |

### Transport / حمل‌ونقل

| Model | GLB variants | Mesh counts (per variant) | Source |
|---|---|---|---|
| tevy-semi-truck | [lod1](transport-01.zip) | 18 | [tevy](https://tevy.dev/models/semi-truck) |
| tevy-forklift | [lod1](transport-01.zip) | 23 | [tevy](https://tevy.dev/models/forklift) |
| tevy-wooden-pallet | [lod1](transport-01.zip) | 1 | [tevy](https://tevy.dev/models/wooden-pallet) |
| tevy-wrapped-pallet-load | [lod1](transport-01.zip) | 2 | [tevy](https://tevy.dev/models/wrapped-pallet-load) |
| tevy-pickup-truck | [lod1](transport-01.zip) | 16 | [tevy](https://tevy.dev/models/pickup-truck) |

### Finale / پایان

| Model | GLB variants | Mesh counts (per variant) | Source |
|---|---|---|---|
| grab-doner-kebab | [GLB](finale-01.zip) | 1 | [Grab3D](https://grab3d.com/models/food/doner-kebab/) |

## Verification and licensing

- All 56 source files passed structural GLB and SHA-256 checks; all ZIP contents checked against manifest.
- 30 GLBs previously imported headlessly with Blender 4.3.2 and confirmed to contain polygon geometry. 26 compressed GLBs passed structural checks but were not decoded/imported in Blender. Actual Three.js visual and animation checks not performed. No GPU or video render.
- Source pages identify assets as CC0; exact links are preserved. No generated models, user narration, project video or private studio files are included.
