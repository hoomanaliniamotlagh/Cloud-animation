# HORO – Industrial cattle farm 3D asset pack

Reusable GLB asset library for animated agricultural, feed-mill, biogas and food logistics scenes. No private narration, video or project code is included.

## For Codex / HORO Studio

1. Open the private `hoomanaliniamotlagh/AI-Animation-Studio-` project workspace and read its `AGENTS.md`, README and current technical documentation. Follow the studio's existing rendering workflow.
2. Read **[manifest.json](manifest.json)** first. Each asset has an archive, source, CC0 license, exact SHA-256, triangle count, unique mesh count, node names, skins, animation clip names and required extensions.
3. Fetch only the relevant archives from this directory; unzip each into the same local project assets directory, retaining `models/`. Do not unpack into or overwrite the studio source tree. Verify per-file SHA-256 and archive SHA-256 against the manifest.
4. GLB files that require `EXT_meshopt_compression`, `KHR_mesh_quantization`, and `KHR_texture_basisu` (Tevy): use the installed Three.js GLTFLoader + MeshoptDecoder and KTX2Loader with the matching local Basis transcoder files. Do not fetch runtime dependencies from an uncontrolled CDN. Use `KTX2Loader.detectSupport(renderer)` when a renderer is available. If compression decoding fails, use the uncompressed alternative or convert deliberately; do not silently substitute placeholder geometry.
5. glTF uses Y-up. Normalize model bounds, floor contact, heading and scale before staging. Many assets contain independent named mesh nodes, but that is not proof of mechanical pivots or articulation. Inspect the node hierarchy and set pivots using Three.js groups. Animate construction with sequential assembly and clear part motion. For original supplements, use group names such as `paddle_shaft`, `roof_removable`, `rear_door_hinge_*`, `press_head_pivot`, and `wheel_pivot`. They contain no baked animation.
6. Cattle: Carve dairy cow has 9 named animation clips; Tevy dairy cow has idle/graze/trot/walk and LOD0/1/2. These are dairy-breed proxies, not accurate beef calves. The separate HORO stylized beef cow has hip/knee/neck/head/tail groups and ear tags; animate procedurally. Use animated characters in the foreground and LOD2 or kernel low-poly cow for distant herds, batch repeated static parts with InstancedMesh; never render 12,000 detailed skinned cows at once. Use modular barn repetition for aerial shots. The models are not engineering-scale drawings.
7. For processing, use clean, non-graphic equipment/boxed products, stylized packaged food, pumps, automated conveyor and pallets. The kernel diesel generator is a generic visual stand-in, not equipment certified to run on methane. HORO reefer trailer add-on is a separate insulated cargo body and cooling unit; align with truck chassis rather than stacking overlapping trailers. Retail chiller is optional, not a cold-storage warehouse.
8. Preserve original narration timing and use the studio sound and typography workflow. Test low-cost preview only when authorized; use LODs, camera culling, cached frames. Do not install new render engines or use paid services automatically. Do not commit generated project renders or modify the private studio without approval.

## Download archives

All archives below are independently extractable ZIP files; use the manifest to select specific models. The source links and licensing records are preserved inside every archive. 
- [livestock-01.zip](livestock-01.zip) — 1 GLB files, 2.30 MB
- [livestock-02.zip](livestock-02.zip) — 1 GLB files, 1.94 MB
- [livestock-03.zip](livestock-03.zip) — 2 GLB files, 1.97 MB
- [livestock-04.zip](livestock-04.zip) — 7 GLB files, 2.18 MB
- [livestock-05.zip](livestock-05.zip) — 8 GLB files, 0.29 MB
- [feed-01.zip](feed-01.zip) — 1 GLB files, 1.71 MB
- [feed-02.zip](feed-02.zip) — 1 GLB files, 1.67 MB
- [feed-03.zip](feed-03.zip) — 1 GLB files, 1.65 MB
- [feed-04.zip](feed-04.zip) — 2 GLB files, 2.11 MB
- [feed-05.zip](feed-05.zip) — 7 GLB files, 2.64 MB
- [feed-06.zip](feed-06.zip) — 8 GLB files, 0.05 MB
- [biogas-01.zip](biogas-01.zip) — 6 GLB files, 0.22 MB
- [processing-01.zip](processing-01.zip) — 3 GLB files, 1.41 MB
- [processing-02.zip](processing-02.zip) — 10 GLB files, 0.88 MB
- [transport-01.zip](transport-01.zip) — 6 GLB files, 2.54 MB
- [finale-01.zip](finale-01.zip) — 2 GLB files, 0.87 MB


## Verification and licensing

- 56 downloaded GLBs, including 26 Meshopt/Basis compressed Tevy LOD files; 10 original lightweight visual supplements (66 GLBs total, counting LOD variants separately).
- All 66 passed GLB v2 structural, byte length, buffer-bound, mesh, SHA-256 and archive CRC checks; no external image/buffer files are required.
- 40 uncompressed GLBs were imported headlessly with Blender 4.3.2 and confirmed to contain polygon geometry. The 26 compressed files were checked structurally but NOT decoded/imported in Blender. Actual Three.js visual and animation testing remains outstanding. No video or GPU render performed.
- Sources: kernelCAD, Tevy, Grab3D, Carve. Their source pages identify the included models as CC0; source and pinned download URLs are recorded. Original procedural models are also released CC0-1.0; the included Blender script regenerates them. Some models are visual proxies rather than exact machine or cattle breeds, as identified in the manifest. No brand-specific CAD, private project assets or user script are included.
